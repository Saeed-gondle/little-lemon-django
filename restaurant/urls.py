from django.urls import path
from . import views

app_name = 'restaurant'
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('menu/', views.menu, name='menu'),
    path('menu/<int:pk>/', views.menu_item, name='menu_item'),
    path('book/', views.book, name='book'),
    path('bookings/', views.bookings, name='bookings'),
    path('bookings/api/', views.bookings_api, name='bookings_api'),
    path('test-static/', views.test_static, name='test_static'),
    path('test-images/', views.test_images, name='test_images'),
] 