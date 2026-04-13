from django.shortcuts import redirect, render
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView
from .forms import LoginForm, RegisterForm, Loginform2, RegisterForm2
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib import messages

# Create your views here.
# 1. Class-based views for login, logout, and registration
class UserLoginView(LoginView):
    template_name = 'authentication/login.html'
    redirect_authenticated_user = True
class UserLogoutView(LogoutView):
    next_page = '/'
class UserRegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'authentication/register.html'
    success_url = reverse_lazy('login') 


#function based views for login and register
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now login.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'authentication/register.html', {'form': form})

def login(request):
    if request.method == 'POST':
        form = Loginform2(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Login successful.')
            return redirect('homepage')
    else:
        form = Loginform2()
    return render(request, 'authentication/login.html', {'form': form})   




def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if password == confirm_password:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.set_password(password)
            user.save()
            messages.success(request, 'Registration successful. You can now login.')
            return redirect('login_user')
    context = {
        'form': RegisterForm()
    }
    return render(request, 'authentication/register.html', context)

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, 'Login successful.')
            return redirect('homepage')
    context = {
        'form': LoginForm()
    }
    
    return render(request, 'authentication/login.html', context)
def logout_user(request):
    logout(request)
    return redirect('homepage')

def register_user(request):
    if request.method == 'POST':
        form = RegisterForm2(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login_user')
    else:
        form = RegisterForm2()
    return render(request, 'authentication/register.html', {'form': form})