from django.urls import path
from . import views

urlpatterns = [
    # 1. LANDING PAGE (Custom Welcome Screen without password): Matches http://127.0.0.1:8000/
    path('', views.landing_page, name='landing'),
    
    # 2. READ (List all patients): Matches http://127.0.0.1:8000/list/
    path('list/', views.patient_list, name='patient_list'),
    
    # 3. CREATE (Add a new patient): Matches http://127.0.0.1:8000/add/
    path('add/', views.patient_create, name='patient_create'),
    
    # 4. UPDATE (Edit a patient by ID): Matches http://127.0.0.1:8000/edit/3/
    path('edit/<int:pk>/', views.patient_update, name='patient_update'),
    
    # 5. DELETE (Remove a patient by ID): Matches http://127.0.0.1:8000/delete/3/
    path('delete/<int:pk>/', views.patient_delete, name='patient_delete'),
]