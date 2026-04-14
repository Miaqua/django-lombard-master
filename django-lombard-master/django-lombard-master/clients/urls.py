from django.urls import path
from . import views

app_name = 'clients'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('buyout/<int:pk>', views.buyout, name='buyout'),
    path('extend/<int:pk>', views.extend, name='extend'),
]