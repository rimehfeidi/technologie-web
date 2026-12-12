from django import forms

from .models import Appointment

DATETIME_LOCAL_FORMAT = '%Y-%m-%dT%H:%M'


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        # created_at et updated_at sont automatiques : on ne les affiche pas
        fields = ['doctor', 'patient', 'appointment_date', 'duration_minutes',
                  'status', 'reason', 'prescription']
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}, format=DATETIME_LOCAL_FORMAT,
            ),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'doctor': 'Médecin',
            'patient': 'Patient',
            'appointment_date': 'Date et heure',
            'duration_minutes': 'Durée (minutes)',
            'status': 'Statut',
            'reason': 'Motif',
            'prescription': 'Ordonnance (PDF)',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['appointment_date'].input_formats = [DATETIME_LOCAL_FORMAT, '%Y-%m-%dT%H:%M:%S']

    def clean(self):
        cleaned = super().clean()
        doctor = cleaned.get('doctor')
        date = cleaned.get('appointment_date')
        if doctor and date:
            # Un médecin ne peut pas avoir deux rendez-vous au même moment
            conflict = Appointment.objects.filter(doctor=doctor, appointment_date=date)
            if self.instance.pk:
                conflict = conflict.exclude(pk=self.instance.pk)
            if conflict.exists():
                self.add_error(
                    'appointment_date',
                    f"{doctor} a déjà un rendez-vous à cette date et heure. Choisissez un autre créneau.",
                )
        return cleaned
