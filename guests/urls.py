from django.urls import path
from . import views

urlpatterns = [
    path('event/<int:event_id>/', views.guest_list, name='guest_list'),
    path('scanner/', views.qr_scanner, name='qr_scanner'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
]
