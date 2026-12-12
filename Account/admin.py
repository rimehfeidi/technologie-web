from django.contrib import admin

from .models import Specialty, Patient, Doctor, User
from django.contrib.auth.admin import UserAdmin
from Appointement.models import Appointment

# Register your models here.


class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    search_fields = ('name',)
    ordering = ('name',)
    list_filter = ('name',)


class AppointmentInline(admin.TabularInline):
    model = Appointment
    extra = 1
    readonly_fields = ('created_at', 'updated_at')


class PatientAdmin(admin.ModelAdmin):
    inlines = [AppointmentInline]
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date',)
    search_fields = ('username', 'email', 'first_name', 'last_name', 'national_id', 'phone',)
    ordering = ('last_name',)
    list_filter = ('birth_date',)
    fields = ('username', 'password', 'first_name', 'last_name', 'email',
              'national_id', 'phone', 'birth_date')

    def get_readonly_fields(self, request, obj=None):
        # national_id : identifiant métier, non modifiable après création
        if obj:
            return ('national_id',)
        return ()

    def save_model(self, request, obj, form, change):
        # Hacher le mot de passe saisi en clair
        if not change or 'password' in form.changed_data:
            obj.set_password(form.cleaned_data['password'])
        super().save_model(request, obj, form, change)


class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'license_number', 'phone',)
    search_fields = ('username', 'email', 'first_name', 'last_name', 'license_number', 'phone',)
    ordering = ('last_name',)
    list_filter = ('specialties',)
    filter_horizontal = ('specialties',)
    fields = ('username', 'password', 'first_name', 'last_name', 'email',
              'license_number', 'phone', 'specialties')

    def get_readonly_fields(self, request, obj=None):
        # license_number : identifiant métier, non modifiable après création
        if obj:
            return ('license_number',)
        return ()

    def save_model(self, request, obj, form, change):
        # Hacher le mot de passe saisi en clair
        if not change or 'password' in form.changed_data:
            obj.set_password(form.cleaned_data['password'])
        super().save_model(request, obj, form, change)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Information", {'fields': ('first_name', 'last_name', 'email', )}),
    )
    fieldsets = (
        ("Information", {'fields': ('first_name', 'last_name', 'email', )}),
        ("cred", {'fields': ('username', 'password', )}),
    )

    actions = ['add_staff', ]

    @admin.action(description='Marquer les utilisateurs sélectionnés comme personnel')
    def add_staff(self, request, queryset):
        updated = queryset.update(is_staff=True)
        self.message_user(request, f"{updated} utilisateur(s) marqué(s) comme personnel.")


admin.site.register(Specialty, SpecialtyAdmin)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient, PatientAdmin)