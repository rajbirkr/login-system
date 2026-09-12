from django.contrib import messages
from django.shortcuts import render ,redirect
from django.http import HttpResponse
from .froms import signup_form , signin_form
# Create your views here.
from .models import user_info # need to add this import to access the user_info model

def home(request):

    return render(request,'authentication/index.html')
    # return HttpResponse("<h1>Welcome to the Home Page</h1>")

def signup(request):

    if request.method == 'POST':
        form = signup_form(request.POST)
        if form.is_valid():
            if form.cleaned_data['password'] != form.cleaned_data['confirm_password']:
                messages.error(request, 'Passwords do not match. Please try again.')
                return redirect('signup')  # Redirect back to signup page if passwords don't match  
            form.save()
            print(form.cleaned_data)
            messages.success(request, 'Account created successfully! Please sign in.')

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



def welcome(request, name):
    return render(request,'authentication/welcome.html', {'name': name})

def signout(request):
    # return render(request,'signout.html')
    return redirect('home')  # Redirect to home page after signout
    # return HttpResponse("<h1>Welcome to the Signout Page</h1>")