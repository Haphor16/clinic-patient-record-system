from django.urls import path
from . import views

urlpatterns = [
    # Read (List all patients): Matches http://127.0.0.1:8000/patients/
    path('', views.patient_list, name='patient_list'),
    
    # Create (Add a new patient): Matches http://127.0.0.1:8000/patients/add/
    path('add/', views.patient_create, name='patient_create'),
    
    # Update (Edit a patient by ID): Matches http://127.0.0.1:8000/patients/edit/3/
    path('edit/<int:pk>/', views.patient_update, name='patient_update'),
    
    # Delete (Remove a patient by ID): Matches http://127.0.0.1:8000/patients/delete/3/
    path('delete/<int:pk>/', views.patient_delete, name='patient_delete'),
]