from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import AppointmentForm
from .models import Appointment


def welcome(request):
    return render(request, 'appointment/welcome.html')


class AppointmentListView(ListView):
    """Liste des rendez-vous (page d'accueil du site)."""
    model = Appointment
    template_name = 'appointment/appointments_list.html'
    context_object_name = 'appointments'
    queryset = Appointment.objects.select_related('doctor', 'patient')


class AppointmentDetailView(DetailView):
    """Détail d'un rendez-vous."""
    model = Appointment
    template_name = 'appointment/appointment_details.html'
    context_object_name = 'appointment'


class AppointmentCreateView(SuccessMessageMixin, CreateView):
    """Création : le formulaire vérifie aussi qu'il n'y a pas de conflit d'horaire."""
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointment/appointment_form.html'
    success_url = reverse_lazy('Appointement:appointment_list')
    success_message = "Le rendez-vous a été créé avec succès."


class AppointmentUpdateView(SuccessMessageMixin, UpdateView):
    """Modification d'un rendez-vous (y compris l'ordonnance PDF)."""
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointment/appointment_form.html'
    context_object_name = 'appointment'
    success_url = reverse_lazy('Appointement:appointment_list')
    success_message = "Le rendez-vous a été modifié avec succès."


class AppointmentDeleteView(SuccessMessageMixin, DeleteView):
    """Suppression après page de confirmation."""
    model = Appointment
    template_name = 'appointment/appointment_confirm_delete.html'
    context_object_name = 'appointment'
    success_url = reverse_lazy('Appointement:appointment_list')
    success_message = "Le rendez-vous a été supprimé."
