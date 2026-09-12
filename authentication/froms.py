from django import forms

from .models import user_info


class signup_form(forms.ModelForm):
    class Meta:
        model = user_info
        fields ="__all__"

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

class signin_form(forms.ModelForm):
    class Meta:
        model = user_info
        fields = ['username', 'password']

    password = forms.CharField(
        widget=forms.PasswordInput()
    )