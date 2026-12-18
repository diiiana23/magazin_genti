#Lab 3 - Task 1
from django.db import models
#Lab 6 - Task
from django.contrib.auth.models import AbstractUser
from django.conf import settings
#Lab 9 - Task 1
from django.urls import reverse

class Brand(models.Model):
    class Meta:
        ordering = ["nume"]
        verbose_name_plural = "Branduri"
    id_brand = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=200, unique=True,
        error_messages={
            "blank": "Numele brandului este obligatoriu!",
            "unique": "Exista deja un brand cu acest nume!",
        },
    )
    descriere = models.CharField(max_length=200, null=True, blank=True,)
    site_oficial = models.URLField(max_length=100, null=True, blank=True,
        error_messages={
            "invalid": "Introduceti o adresa URL valida!",
        },
    )
    email_contact = models.EmailField(max_length=100, null=True, blank=True,
        error_messages={
            "invalid": "Introduceti o adresa de email valida!",
        },
    )
    def __str__(self):
        return self.nume
    #Lab 9 - Task 1
    def get_absolute_url(self):
        return reverse("detalii_brand", kwargs={"id": self.id_brand})

class Categorie(models.Model):
    class Meta:
        verbose_name_plural = "Categorii"
    id_categorie = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=100, unique=True,
        error_messages={
            "blank": "Numele categoriei este obligatoriu!",
            "unique": "Exista deja o categorie cu acest nume!",
        },
    )
    descriere = models.CharField(max_length=100, null=True, blank=True,)
    sigla = models.ImageField(upload_to="categorii/", max_length=200)
    culoare = models.CharField(max_length=100)
    este_activa = models.BooleanField(default=True)
    def __str__(self):
        return self.nume
    #Lab 9 - Task 1
    def get_absolute_url(self):
        return reverse("detalii_categorie", kwargs={"id": self.id_categorie})

class Produs(models.Model):
    class Meta:
        verbose_name_plural = "Produse"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="produs_pret_pozitiv",
                violation_error_message="Pretul produsului trebuie sa fie pozitiv!",
            )
        ]
    id_produs = models.AutoField(primary_key=True)
    imagini = models.ImageField(upload_to="produse/", max_length=200)
    descriere = models.CharField(max_length=300)
    culoare = models.CharField(max_length=50)
    material = models.CharField(max_length=100, default="nespecificat")
    sex = models.CharField(max_length=10,
        choices=[
            ('feminin', 'Feminin'),
            ('masculin', 'Masculin'),
            ('unisex', 'Unisex')
        ],
        default = 'unisex'
    )
    pret = models.DecimalField(max_digits=10, decimal_places=2)
    data_adaugare = models.DateTimeField(auto_now_add=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="produse")
    categorii = models.ManyToManyField(Categorie, related_name="produse")
    def __str__(self):
        return self.descriere
    #Lab 9 - Task 1
    def get_absolute_url(self):
        return reverse("detalii_produs", kwargs={"id": self.id_produs})

class Oferta(models.Model):
    class Meta:
        verbose_name_plural = "Oferte"
        ordering = ["data_inceput"]
        indexes = [models.Index(fields=["data_inceput", "data_final"], name="oferta_interval_idx")]
        constraints = [
            models.CheckConstraint(
                condition=(models.Q(discount__gte=0) & models.Q(discount__lte=100)),
                name="oferta_discount_valid",
                violation_error_message=("Discountul trebuie sa fie intre 0 si 100!"),
            ),
            models.CheckConstraint(
                condition=models.Q(data_final__gte=models.F("data_inceput")),
                name="oferta_interval_valid",
                violation_error_message=("Data de final trebuie sa fie dupa data de inceput!"),
            ),
        ]
    id_oferta = models.AutoField(primary_key=True)
    tip = models.CharField(max_length=100,
        choices=[
            ("procentuala", "Reducere procentuala"),
            ("sezoniera", "Oferta sezoniera"),
            ("lichidare", "Lichidare de stoc"),
        ],
        default="procentuala",
    )
    descriere = models.CharField(max_length=200)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0,
        help_text="Introduceti procentul reducerii, intre 0 si 100"
    )
    data_inceput = models.DateField(help_text="Selectati data de inceput a ofertei.")
    data_final = models.DateField(help_text="Selectati data de final a ofertei.")
    produse = models.ManyToManyField(Produs, related_name="oferte", blank=True)
    def __str__(self):
        return f"{self.get_tip_display()} - {self.discount}%"
    #Lab 9 - Task 1
    def get_absolute_url(self):
        return reverse("detalii_oferta", kwargs={"id": self.id_oferta})


class Eveniment(models.Model):
    class Meta:
        verbose_name_plural = "Evenimente"
        ordering = ["data_incepere"]
        indexes = [models.Index(fields=["data_incepere", "data_final"], name="eveniment_interval_idx")]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(data_final__gte=models.F("data_incepere")),
                name="eveniment_interval_valid",
                violation_error_message=("Data de final trebuie sa fie dupa data de incepere!"),
            ),
        ]
    id_eveniment = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=100)
    descriere = models.CharField(max_length=200)
    data_incepere = models.DateField(
        help_text="Selectati data de incepere a evenimentului.",
        error_messages={
            "invalid": "Introduceti o data de incepere valida!",
        },
    )
    data_final = models.DateField(
        help_text="Selectati data de final a evenimentului.",
        error_messages={
            "invalid": "Introduceti o data de final valida!",
        },
    )
    produse = models.ManyToManyField(Produs, related_name="evenimente", blank=True)
    def __str__(self):
        return self.nume
    #Lab 9 - Task 1
    def get_absolute_url(self):
        return reverse("detalii_eveniment", kwargs={"id": self.id_eveniment})

class LotProdus(models.Model):
    class Meta:
        verbose_name = "Lot de produse"
        verbose_name_plural = "Loturi de produse"
        ordering = ["-data_intrare"]
        indexes = [models.Index(fields=["data_intrare"], name="lot_data_intrare_idx")]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(cantitate__gt=0),
                name="lot_cantitate_pozitiva",
                violation_error_message=("Cantitatea lotului trebuie sa fie mai mare decat 0!"),
            ),
            models.CheckConstraint(
                condition=models.Q(cost__gt=0),
                name="lot_cost_pozitiv",
                violation_error_message=("Costul lotului trebuie sa fie mai mare decat 0!"),
            ),
        ]
    id_lot = models.AutoField(primary_key=True)
    cantitate = models.IntegerField(
        error_messages={
            "invalid": "Introduceti un numar intreg pentru cantitate!",
        },
    )
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    data_intrare = models.DateField(
        error_messages={
            "invalid": "Introduceti o data valida!",
        },
    )
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="loturi")
    def __str__(self):
        return f"Lot {self.id_lot} - {self.produs}"


#Lab 6 - Task - ex 2
class Utilizator(AbstractUser):
    nume = models.CharField(max_length=200)
    telefon = models.CharField(max_length=20)
    tara = models.CharField(max_length=50)
    oras = models.CharField(max_length=50)
    strada = models.CharField(max_length=50)
    data_inregistrare = models.DateField(auto_now_add=True)
    #Lab 9 - Task 2
    email_confirmat = models.BooleanField(default=False)
    def __str__(self):
        return self.username

class Profil(models.Model):
    class Meta:
        verbose_name_plural = "Profiluri"
    id_profil = models.AutoField(primary_key=True)
    judet = models.CharField(max_length=150, null=True, blank=True)
    cod_postal = models.CharField(max_length=50, null=True, blank=True)
    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profil")
    def __str__(self):
        return f"Profil {self.utilizator.username}"

class Angajat(models.Model):
    class Meta:
        verbose_name_plural = "Angajati"
    id_angajat = models.AutoField(primary_key=True)
    functie = models.CharField(max_length=100)
    data_angajare = models.DateField()
    salariu = models.DecimalField(max_digits=10, decimal_places=2)
    activ = models.BooleanField(default=True)
    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="angajat")
    departament = models.ForeignKey("Departament", on_delete=models.PROTECT, related_name="angajati")
    def __str__(self):
        return f"{self.utilizator.username} - {self.functie}"

class Departament(models.Model):
    class Meta:
        verbose_name_plural = "Departamente"
    id_departament = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=100)
    descriere = models.CharField(max_length=200)
    email = models.EmailField(max_length=100)
    sef = models.ForeignKey(Angajat, on_delete=models.SET_NULL, null=True, blank=True, related_name="departamente_conduse")
    def __str__(self):
        return self.nume

class Favorit(models.Model):
    class Meta:
        verbose_name_plural = "Favorite"
    id_favorit = models.AutoField(primary_key=True)
    data_adaugare = models.DateField(auto_now_add=True)
    redus = models.BooleanField(default=False)
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorite")
    produse = models.ManyToManyField(Produs, related_name="favorite", blank=True)
    def __str__(self):
        return f"Favorit {self.id_favorit}"

class Review(models.Model):
    class Meta:
        verbose_name_plural = "Review-uri"
    id_review = models.AutoField(primary_key=True)
    nota = models.DecimalField(max_digits=10, decimal_places=1)
    mesaj = models.CharField(max_length=250)
    data_publicare = models.DateField(auto_now_add=True)
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviewuri")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="reviewuri")
    def __str__(self):
        return f"Review {self.id_review}"

class Voucher(models.Model):
    class Meta:
        verbose_name_plural = "Vouchere"
    id_voucher = models.AutoField(primary_key=True)
    cod = models.CharField(max_length=250)
    valoare = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.cod

class Comanda(models.Model):
    class Meta:
        verbose_name_plural = "Comenzi"
    id_comanda = models.AutoField(primary_key=True)
    data_plasare = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20,
        choices=[
            ("plasata", "Plasata"),
            ("procesata", "Procesata"),
            ("expediata", "Expediata"),
            ("livrata", "Livrata"),
            ("anulata", "Anulata"),
        ],
        default="plasata"
    )
    curier = models.BooleanField(default=True)
    metoda_plata = models.CharField(max_length=10,
        choices=[
            ("card", "Card"),
            ("ramburs", "Ramburs"),
        ],
        default="card"
    )
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comenzi")
    oferta = models.ForeignKey(Oferta, on_delete=models.SET_NULL, null=True, blank=True, related_name="comenzi")
    voucher = models.ForeignKey(Voucher, on_delete=models.SET_NULL, null=True, blank=True, related_name="comenzi")
    produse = models.ManyToManyField(Produs, through="ComandaProdus", related_name="comenzi")
    def __str__(self):
        return f"Comanda {self.id_comanda}"

class ComandaProdus(models.Model):
    class Meta:
        verbose_name = "Produs din comanda"
        verbose_name_plural = "Produse din comenzi"
        constraints = [
            models.UniqueConstraint(
                fields=["comanda", "produs"],
                name="comanda_produs_unic"
            )
        ]
    cantitate = models.IntegerField()
    pret_unitar = models.DecimalField(max_digits=10, decimal_places=2)
    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE, related_name="produse_comanda")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="aparitii_comenzi")
    def __str__(self):
        return f"{self.comanda} - {self.produs}"

