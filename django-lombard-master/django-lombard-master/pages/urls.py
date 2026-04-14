from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services_list, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),
    path('reviews/', views.reviews_list, name='reviews'),
    path('apply/', views.apply, name='apply'),
    path('terms/', views.terms, name='terms'),
]
