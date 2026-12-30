from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

app_name = 'Account'

urlpatterns = [
    # Authentification
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),

    # Spécialités
    path('specialties/', views.SpecialtyListView.as_view(), name='specialty_list'),
    path('specialties/create/', views.SpecialtyCreateView.as_view(), name='specialty_create'),
    path('specialties/<int:pk>/', views.SpecialtyDetailView.as_view(), name='specialty_detail'),
    path('specialties/<int:pk>/update/', views.SpecialtyUpdateView.as_view(), name='specialty_update'),
    path('specialties/<int:pk>/delete/', views.SpecialtyDeleteView.as_view(), name='specialty_delete'),

    # Médecins
    path('doctors/', views.DoctorListView.as_view(), name='doctor_list'),
    path('doctors/create/', views.DoctorCreateView.as_view(), name='doctor_create'),
    path('doctors/<int:pk>/', views.DoctorDetailView.as_view(), name='doctor_detail'),
    path('doctors/<int:pk>/update/', views.DoctorUpdateView.as_view(), name='doctor_update'),
    path('doctors/<int:pk>/delete/', views.DoctorDeleteView.as_view(), name='doctor_delete'),

    # Patients
    path('patients/', views.PatientListView.as_view(), name='patient_list'),
    path('patients/create/', views.PatientCreateView.as_view(), name='patient_create'),
    path('patients/<int:pk>/', views.PatientDetailView.as_view(), name='patient_detail'),
    path('patients/<int:pk>/update/', views.PatientUpdateView.as_view(), name='patient_update'),
    path('patients/<int:pk>/delete/', views.PatientDeleteView.as_view(), name='patient_delete'),

    # Anciennes routes conservées (elles pointent vers les nouvelles vues)
    path('doctors/list/', views.DoctorListView.as_view(), name='doctors_list'),
    path('patients/list/', views.PatientListView.as_view(), name='patients_list'),
    path('list/', views.DoctorListView.as_view(), name='doctor_list_old'),
    path('listView/', views.DoctorListView.as_view(), name='doctor_listView'),
    path('details/<int:pk>/', views.DoctorDetailView.as_view(), name='doctor_details'),
    path('detailsView/<int:pk>/', views.DoctorDetailView.as_view(), name='doctor_details_view'),
]