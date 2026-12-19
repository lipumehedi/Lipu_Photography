from django.urls import path

from . import views

app_name = 'studio'

urlpatterns = [
    path('', views.home, name='home'),
    path('gallery/', views.gallery, name='gallery'),
    path('packages/', views.packages, name='packages'),
    path('booking/', views.booking, name='booking'),
    path('booking/done/', views.booking_done, name='booking_done'),
    path('about/', views.about, name='about'),
]