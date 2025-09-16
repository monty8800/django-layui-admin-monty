from django import forms
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': '用户名', 'autocomplete': 'username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': '密码', 'autocomplete': 'current-password'}))
