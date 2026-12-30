from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import DoctorForm, InscriptionPatientForm, PatientForm, SpecialtyForm
from .models import Doctor, Patient, Specialty


# ============================ Spécialités ============================

class SpecialtyListView(ListView):
    """Liste de toutes les spécialités."""
    model = Specialty
    template_name = 'specialty/specialties_list.html'
    context_object_name = 'specialties'


class SpecialtyDetailView(DetailView):
    """Détail d'une spécialité (avec ses médecins)."""
    model = Specialty
    template_name = 'specialty/specialty_details.html'
    context_object_name = 'specialty'


class SpecialtyCreateView(SuccessMessageMixin, CreateView):
    """Création : affiche le formulaire, enregistre puis redirige vers la liste."""
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'specialty/specialty_form.html'
    success_url = reverse_lazy('Account:specialty_list')
    success_message = "La spécialité a été créée avec succès."


class SpecialtyUpdateView(SuccessMessageMixin, UpdateView):
    """Modification d'une spécialité existante."""
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'specialty/specialty_form.html'
    success_url = reverse_lazy('Account:specialty_list')
    success_message = "La spécialité a été modifiée avec succès."


class SpecialtyDeleteView(SuccessMessageMixin, DeleteView):
    """Suppression : page de confirmation (GET) puis suppression (POST)."""
    model = Specialty
    template_name = 'specialty/specialty_confirm_delete.html'
    context_object_name = 'specialty'
    success_url = reverse_lazy('Account:specialty_list')
    success_message = "La spécialité a été supprimée."


# ============================ Médecins ============================

class DoctorListView(ListView):
    """Liste des médecins."""
    model = Doctor
    template_name = 'doctor/doctors_list.html'
    context_object_name = 'doctors'
    queryset = Doctor.objects.prefetch_related('specialties')


class DoctorDetailView(DetailView):
    """Détail d'un médecin."""
    model = Doctor
    template_name = 'doctor/doctor_details.html'
    context_object_name = 'doctor'


class DoctorCreateView(SuccessMessageMixin, CreateView):
    """Création d'un médecin (le mot de passe est haché dans DoctorForm.save)."""
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctor/doctor_form.html'
    success_url = reverse_lazy('Account:doctor_list')
    success_message = "Le médecin a été créé avec succès."


class DoctorUpdateView(SuccessMessageMixin, UpdateView):
    """Modification d'un médecin (mot de passe facultatif)."""
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctor/doctor_form.html'
    context_object_name = 'doctor'
    success_url = reverse_lazy('Account:doctor_list')
    success_message = "Le médecin a été modifié avec succès."


class DoctorDeleteView(SuccessMessageMixin, DeleteView):
    """Suppression d'un médecin après confirmation."""
    model = Doctor
    template_name = 'doctor/doctor_confirm_delete.html'
    context_object_name = 'doctor'
    success_url = reverse_lazy('Account:doctor_list')
    success_message = "Le médecin a été supprimé."


# ============================ Patients ============================

class PatientListView(ListView):
    """Liste des patients."""
    model = Patient
    template_name = 'patient/patients_list.html'
    context_object_name = 'patients'


class PatientDetailView(DetailView):
    """Détail d'un patient."""
    model = Patient
    template_name = 'patient/patient_details.html'
    context_object_name = 'patient'


class PatientCreateView(SuccessMessageMixin, CreateView):
    """Création d'un patient (le mot de passe est haché dans PatientForm.save)."""
    model = Patient
    form_class = PatientForm
    template_name = 'patient/patient_form.html'
    success_url = reverse_lazy('Account:patient_list')
    success_message = "Le patient a été créé avec succès."


class PatientUpdateView(SuccessMessageMixin, UpdateView):
    """Modification d'un patient (mot de passe facultatif)."""
    model = Patient
    form_class = PatientForm
    template_name = 'patient/patient_form.html'
    context_object_name = 'patient'
    success_url = reverse_lazy('Account:patient_list')
    success_message = "Le patient a été modifié avec succès."


class PatientDeleteView(SuccessMessageMixin, DeleteView):
    """Suppression d'un patient après confirmation."""
    model = Patient
    template_name = 'patient/patient_confirm_delete.html'
    context_object_name = 'patient'
    success_url = reverse_lazy('Account:patient_list')
    success_message = "Le patient a été supprimé."


# ============================ Inscription ============================

def register(request):
    """Page d'inscription : un patient crée lui-même son compte.
    UserCreationForm vérifie les deux mots de passe et les enregistre hachés."""
    if request.method == 'POST':
        form = InscriptionPatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Compte créé. Vous pouvez vous connecter.")
            return redirect('Account:login')
    else:
        form = InscriptionPatientForm()
    return render(request, 'register.html', {'form': form})