from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')),
    path('clients/', include('clients.urls')),
    path('reviews/', include('reviews.urls')),    
    path('services/', include('services.urls')),
]
