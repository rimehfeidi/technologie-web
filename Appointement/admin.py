from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment

# Register your models here.


class AppointmentDateFilter(admin.SimpleListFilter):
    # Filtre personnalisé sur la date du rendez-vous
    title = 'date du rendez-vous'
    parameter_name = 'periode'

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
            ('past', 'Passés'),
        )

    def queryset(self, request, queryset):
        now = timezone.now()
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())   # lundi
            end = start + timedelta(days=6)                    # dimanche
            return queryset.filter(appointment_date__date__range=(start, end))
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gte=now)
        if self.value() == 'past':
            return queryset.filter(appointment_date__lt=now)
        return queryset


class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'appointment_date', 'doctor', 'patient', 'status', 'duration_minutes', 'created_at',)
    search_fields = ('reason', 'doctor__username', 'doctor__last_name', 'patient__username', 'patient__last_name',)
    ordering = ('appointment_date',)
    list_filter = (AppointmentDateFilter, 'status', 'doctor',)
    fields = ('doctor', 'patient', 'appointment_date', 'duration_minutes',
              'status', 'reason', 'prescription', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

    actions = ['confirm_appointments', 'cancel_appointments', ]

    @admin.action(description='Confirmer les rendez-vous sélectionnés')
    def confirm_appointments(self, request, queryset):
        updated = queryset.update(status=Appointment.Status.CONFIRMED)
        self.message_user(request, f"{updated} rendez-vous confirmé(s).")

    @admin.action(description='Annuler les rendez-vous sélectionnés')
    def cancel_appointments(self, request, queryset):
        updated = queryset.update(status=Appointment.Status.CANCELLED)
        self.message_user(request, f"{updated} rendez-vous annulé(s).")


admin.site.register(Appointment, AppointmentAdmin)
