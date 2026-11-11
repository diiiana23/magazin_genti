#Lab 3 - Task 1
from django.db import models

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
    
