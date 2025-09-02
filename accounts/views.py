
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Login view
def login_view(request):
	if request.user.is_authenticated:
		return redirect('dashboard')
	if request.method == 'POST':
		username = request.POST.get('username')
		password = request.POST.get('password')
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			return redirect('dashboard')
		else:
			messages.error(request, 'Invalid username or password.')
	return render(request, 'accounts/login.html')

# Logout view
def logout_view(request):
	logout(request)
	return redirect('login')

# Dashboard view
@login_required(login_url='login')
def dashboard_view(request):
	return render(request, 'accounts/dashboard.html')
