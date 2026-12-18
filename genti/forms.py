from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Utilizator, Profil

#Lab 6 - Task - ex 3
class CustomUserCreationForm(UserCreationForm):
  judet = forms.CharField(required=False, label="Judet (optional)")
  cod_postal = forms.CharField(required=False, label="Cod postal (optional)")
  class Meta:
    model = Utilizator
    fields = ("username", "first_name", "last_name", "email", "nume", "telefon",
      "tara", "oras", "strada", "judet", "cod_postal",
      "password1", "password2",)
  def clean_telefon(self):
    telefon = self.cleaned_data.get("telefon")
    if not telefon.isdigit():
      raise forms.ValidationError("Numarul de telefon trebuie sa contina doar cifre!")
    if len(telefon) != 10:
      raise forms.ValidationError("Numarul de telefon trebuie sa aiba 10 cifre!")
    return telefon
  def clean_tara(self):
    tara = self.cleaned_data.get("tara")
    if not tara.replace(" ", "").isalpha():
      raise forms.ValidationError("Tara trebuie sa contina doar litere!")
    return tara
  def clean_oras(self):
    oras = self.cleaned_data.get("oras")
    if not oras.replace(" ", "").isalpha():
      raise forms.ValidationError("Orasul trebuie sa contina doar litere!")
    return oras
  def save(self, commit=True):
    utilizator = super().save(commit=False)
    if commit:
      utilizator.save()
      judet = self.cleaned_data.get("judet")
      cod_postal = self.cleaned_data.get("cod_postal")
      if judet or cod_postal:
        Profil.objects.create(
          utilizator=utilizator,
          judet=judet or None,
          cod_postal=cod_postal or None,
        )
    return utilizator

# Lab 6 - Task - ex 4
class CustomAuthenticationForm(AuthenticationForm):
  ramane_logat = forms.BooleanField(required=False, initial=False, label="Ramaneti logat")
  def clean(self):
    cleaned_data = super().clean()
    ramane_logat = self.cleaned_data.get("ramane_logat")
    return cleaned_data

# Lab 6 - Task - ex 5
class ActualizareDateForm(forms.ModelForm):
  judet = forms.CharField(required=False, label="Judet (optional)",)
  cod_postal = forms.CharField(required=False, label="Cod postal (optional)",)
  class Meta:
    model = Utilizator
    fields = ("first_name", "last_name", "email", "nume", "telefon",
      "tara", "oras", "strada", "judet", "cod_postal",)
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    profil = Profil.objects.filter(utilizator=self.instance).first()
    if profil:
      self.fields["judet"].initial = profil.judet
      self.fields["cod_postal"].initial = profil.cod_postal
  def save(self, commit=True):
    utilizator = super().save(commit=commit)
    if commit:
      judet = self.cleaned_data.get("judet")
      cod_postal = self.cleaned_data.get("cod_postal")
      profil = Profil.objects.filter(utilizator=utilizator).first()
      if profil:
        profil.judet = judet or None
        profil.cod_postal = cod_postal or None
        profil.save()
      elif judet or cod_postal:
        Profil.objects.create(
          utilizator=utilizator,
          judet=judet or None,
          cod_postal=cod_postal or None,
        )
    return utilizator