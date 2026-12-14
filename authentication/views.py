from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import render ,redirect
from django.http import HttpResponse
from django.conf import settings

from .froms import signup_form , signin_form
# Create your views here.
from .models import user_info # need to add this import to access the user_info model

def home(request):

    return render(request,'authentication/home.html')
    # return HttpResponse("<h1>Welcome to the Home Page</h1>")

def signup(request):

    if request.method == 'POST':
        form = signup_form(request.POST)
        
        if form.is_valid():
            if user_info.objects.filter(username=form.cleaned_data['username']).exists():
                messages.error(request, 'Username already exists. Please choose a different username.')
                return redirect('signup')  # Redirect back to signup page if username already exists
            
            if user_info.objects.filter(email=form.cleaned_data['email']).exists():
                messages.error(request, 'Email already exists. Please use a different email.')
                return redirect('signup')  # Redirect back to signup page if email already exists
            
            if form.cleaned_data['password'] != form.cleaned_data['confirm_password']:
                messages.error(request, 'Passwords do not match. Please try again.')
                return redirect('signup')  # Redirect back to signup page if passwords don't match  

            if not form.cleaned_data['username'].isalnum():
                messages.error(request, 'Username should only contain letters and numbers.')
                return redirect('signup')  # Redirect back to signup page if username is not alphanumeric
            
            form.save()
            print(form.cleaned_data)
            messages.success(request, 'Account created successfully! Please sign in.')


            #welcome email
            subject = "Welcome to our website!"
            message = f"Hi {form.cleaned_data['first_name']}, thank you for signing up for our website. We hope you enjoy your experience!"
            from_email = settings.EMAIL_HOST_USER
            to_list = [form.cleaned_data['email']]
            send_mail(subject, message, from_email, to_list, fail_silently=True)

            return redirect('signin')  # Redirect to signin page after successful signup

    form = signup_form()

    context = {
        'form': form
    }

    return render(request,'authentication/signup.html', context)
    # return HttpResponse("<h1>Welcome to the Signup Page</h1>")

def signin(request):

    if request.method == 'POST':
        form = signin_form(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                user = user_info.objects.get(username=username)

                if user.password == password :
                    messages.success(request, 'Signin successful!')

                    name = user.first_name

                    return redirect('welcome', name=name)  # Redirect to welcome page after successful signin
                else:
                    return HttpResponse("Wrong password")
                
            except user_info.DoesNotExist:
                return HttpResponse("User not found")

            
    else:

        form = signin_form()
        context = {
            'form': form
        }
        return render(request,'authentication/signin.html', context)
    # return HttpResponse("<h1>Welcome to the Signin Page</h1>")


# @login_required
def welcome(request, name):
    return render(request,'authentication/welcome.html', {'name': name})

def signout(request):
    # return render(request,'signout.html')
    logout(request)  # Log out the user
    return redirect('home')  # Redirect to home page after signout
    # return HttpResponse("<h1>Welcome to the Signout Page</h1>")


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import Userserializer
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from .models import user_info
class RegisterAPI(APIView):
    permission_classes = [AllowAny]

    def post(self,request):

        serializer = Userserializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # token, _ = Token.objects.get_or_create(user=user)
            # return Response({'user':serializer.data,'token':token.key},status=status.HTTP_201_CREATED)
            return Response({'user':serializer.data},status=status.HTTP_201_CREATED)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)