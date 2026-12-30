from django import forms
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.forms import UserCreationForm

from .models import Doctor, Patient, Specialty


# --- Inscription d'un patient (le patient crée lui-même son compte) ---------

class InscriptionPatientForm(UserCreationForm):
    """
    UserCreationForm ajoute automatiquement les champs « Mot de passe »
    et « Confirmation », vérifie qu'ils sont identiques et enregistre
    le mot de passe haché.
    """

    class Meta:
        model = Patient
        fields = ('username', 'email', 'national_id', 'first_name', 'last_name', 'phone', 'birth_date')
        labels = {
            'username': "Nom d'utilisateur",
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'national_id': 'CIN (8 chiffres)',
            'phone': 'Téléphone (8 chiffres)',
            'birth_date': 'Date de naissance',
        }
        widgets = {'birth_date': forms.DateInput(attrs={'type': 'date'})}


# --- Spécialité --------------------------------------------------------------

class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ['name']
        labels = {'name': 'Nom de la spécialité'}


# --- Partie commune à Doctor et Patient (CRUD) -------------------------------

class UserPasswordFormMixin(forms.ModelForm):
    """
    Partie commune à Doctor et Patient (qui héritent de User) :
    champ « mot de passe » obligatoire à la création, facultatif à la modification.
    Le mot de passe est toujours enregistré haché avec set_password().
    """

    password = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput(render_value=False),
        required=True,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Modification : on peut laisser vide pour garder l'ancien mot de passe
            self.fields['password'].required = False
            self.fields['password'].label = 'Nouveau mot de passe'
            self.fields['password'].help_text = 'Laisser vide pour conserver le mot de passe actuel.'
        # password n'est volontairement pas dans Meta.fields : ainsi le champ du formulaire
        # n'écrase jamais le hash enregistré en base (on le traite dans save()).
        self.order_fields(self.field_order)

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            validate_password(password, self.instance)
        return password

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)  # jamais de mot de passe en clair
        if commit:
            user.save()
            self.save_m2m()
        return user


# --- Médecin -----------------------------------------------------------------

class DoctorForm(UserPasswordFormMixin):
    field_order = ['username', 'first_name', 'last_name', 'email', 'password',
                   'license_number', 'phone', 'specialties']

    class Meta:
        model = Doctor
        fields = ['username', 'first_name', 'last_name', 'email',
                  'license_number', 'phone', 'specialties']
        widgets = {'specialties': forms.CheckboxSelectMultiple}
        labels = {
            'username': "Nom d'utilisateur",
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'license_number': "Numéro d'ordre (6 caractères)",
            'phone': 'Téléphone (8 chiffres)',
            'specialties': 'Spécialités',
        }


# --- Patient -----------------------------------------------------------------

class PatientForm(UserPasswordFormMixin):
    field_order = ['username', 'first_name', 'last_name', 'email', 'password',
                   'national_id', 'phone', 'birth_date']

    class Meta:
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email',
                  'national_id', 'phone', 'birth_date']
        widgets = {'birth_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')}
        labels = {
            'username': "Nom d'utilisateur",
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'national_id': 'CIN (8 chiffres)',
            'phone': 'Téléphone (8 chiffres)',
            'birth_date': 'Date de naissance',
        }