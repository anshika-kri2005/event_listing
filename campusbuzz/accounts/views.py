from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User  # ✅ Needed for User creation
from django.contrib.auth.decorators import login_required
from .models import Event
from .forms import EventForm
from django.utils import timezone


# Home page
def home(request):
    return render(request, 'accounts/home.html')


# Signup
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')  # or redirect to 'event_list'
    else:
        form = UserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})


# Login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


# Logout
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')


# Event list
@login_required
def event_list(request):
    events = Event.objects.all().order_by('-date', '-time')
    return render(request, 'accounts/event_list.html', {'events': events})


# Create event
@login_required
def create_event(request):
    print("User:", request.user, "| Authenticated:", request.user.is_authenticated)

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.posted_by = request.user.username
            event.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'accounts/create_event.html', {'form': form})


# Event detail
@login_required
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'accounts/event_detail.html', {'event': event})



@login_required
def dashboard(request):
    events = Event.objects.filter(created_by=request.user).order_by('-date', '-time')
    today = timezone.now().date()
    return render(request, 'accounts/dashboard.html', {
        'events': events,
        'today': today
    })

