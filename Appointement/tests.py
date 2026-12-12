from datetime import datetime, timezone as dt_timezone
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from Account.models import Doctor, Patient, User
from .models import Appointment

# "Maintenant" figé : mercredi 2 décembre 2026 à 12h00
# -> la semaine en cours va du lundi 30/11 au dimanche 06/12
FAKE_NOW = datetime(2026, 12, 2, 12, 0, tzinfo=dt_timezone.utc)


@patch('django.utils.timezone.now', return_value=FAKE_NOW)
class AppointmentDateFilterTest(TestCase):

    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'admin@test.com', 'admin123')
        self.client.force_login(self.admin)

        doctor = Doctor.objects.create(username='doc', first_name='Ali', last_name='Ben',
                                       license_number='123456', phone='12345678')
        patient = Patient.objects.create(username='pat', first_name='Sara', last_name='Trabelsi',
                                         national_id='87654321', phone='87654321',
                                         birth_date='2000-01-01')

        def rdv(date):
            # objects.create() n'appelle pas clean() -> les dates passées sont acceptées
            return Appointment.objects.create(doctor=doctor, patient=patient,
                                              appointment_date=date, reason='test')

        self.past = rdv(datetime(2026, 11, 20, 10, 0, tzinfo=dt_timezone.utc))       # passé
        self.today = rdv(datetime(2026, 12, 2, 15, 0, tzinfo=dt_timezone.utc))       # aujourd'hui
        self.this_week = rdv(datetime(2026, 12, 4, 10, 0, tzinfo=dt_timezone.utc))   # vendredi
        self.next_month = rdv(datetime(2027, 1, 10, 10, 0, tzinfo=dt_timezone.utc))  # mois prochain

        self.url = reverse(f'admin:{Appointment._meta.app_label}_appointment_changelist')

    def filtrer(self, periode):
        """Ouvre la liste admin avec ?periode=... et renvoie les rendez-vous affichés."""
        response = self.client.get(self.url, {'periode': periode})
        self.assertEqual(response.status_code, 200)
        return set(response.context['cl'].queryset)

    def test_today(self, mock_now):
        self.assertEqual(self.filtrer('today'), {self.today})

    def test_week(self, mock_now):
        self.assertEqual(self.filtrer('week'), {self.today, self.this_week})

    def test_upcoming(self, mock_now):
        self.assertEqual(self.filtrer('upcoming'), {self.today, self.this_week, self.next_month})

    def test_past(self, mock_now):
        self.assertEqual(self.filtrer('past'), {self.past})

    def test_sans_filtre(self, mock_now):
        response = self.client.get(self.url)
        self.assertEqual(response.context['cl'].queryset.count(), 4)
