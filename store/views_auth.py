from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

def signup_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('/')
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        messages.success(request, f"Welcome, {username}!")
        return redirect('/')
    return redirect('/')

def signin_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('/')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('/')
    return redirect('/')

def signout_user(request):
    logout(request)
    messages.success(request, "Signed out successfully")
    return redirect('/')
