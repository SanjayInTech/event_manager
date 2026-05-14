from django.urls import path
from . import views

urlpatterns = [
    path('', views.vendor_list, name='vendor_list'),
    path('register/', views.vendor_register, name='vendor_register'),
    path('book/', views.book_vendor, name='book_vendor'),
    path('unbook/', views.unbook_vendor, name='unbook_vendor'),
]
