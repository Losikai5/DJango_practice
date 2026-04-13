from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm




class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control mb-3'}))
    password = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control mb-3'}))

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control mb-3'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control mb-3'}))
    password = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control mb-3'}))
    confirm_password = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control mb-3'}))


class Loginform2(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control mb-3'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control mb-3'}),
        }
class RegisterForm2(UserCreationForm):   
    def __init__(self, *args, **kwargs):
        super(RegisterForm2, self).__init__(*args, **kwargs)
        self.fields['username'].label = "Username"
        self.fields['username'].widget = forms.TextInput(attrs={'class': 'form-control mb-3'})
        self.fields['email'].label = "Email"
        self.fields['email'].widget = forms.EmailInput(attrs={'class': 'form-control mb-3'})
        self.fields['password1'].label = "Password"
        self.fields['password1'].widget = forms.PasswordInput(attrs={'class': 'form-control mb-3'})
        self.fields['password2'].label = "Confirm Password"
        self.fields['password2'].widget = forms.PasswordInput(attrs={'class': 'form-control mb-3'})     
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
       