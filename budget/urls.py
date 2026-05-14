from django.urls import path
from . import views

urlpatterns = [
    path('event/<int:event_id>/', views.expense_list, name='expense_list'),
    path('event/<int:event_id>/delete/<int:pk>/', views.expense_delete, name='expense_delete'),
]
