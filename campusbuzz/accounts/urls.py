# accounts/urls.py
from django.urls import path
from . import views
from accounts import views as account_views
from django.contrib.auth.views import LogoutView
from django.contrib.auth import views as auth_views
from .views import home, signup, event_list, create_event, event_detail, logout_view
from .views import event_list, create_event, event_detail


urlpatterns = [
    path('', home, name='home'),
    path('signup/', signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('events/', views.event_list, name='event_list'),
    path('events/create/', create_event, name='create_event'),
    path('events/<int:event_id>/', event_detail, name='event_detail'),
]

