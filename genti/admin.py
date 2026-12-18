#Lab 3 - Task 1
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Produs, Brand, Categorie, Oferta, Eveniment, LotProdus, Utilizator, Profil, Angajat, Departament, Favorit, Review, Voucher, Comanda, ComandaProdus
from django.utils.html import format_html
import csv
from decimal import Decimal
from django.http import HttpResponse

#Lab 4 - Task admin - ex 8
admin.site.site_title = "Administrare Veloura"
admin.site.site_header = "Administrarea magazinului Veloura"
admin.site.index_title = "Gestionarea magazinului online"
admin.site.site_url = "/genti/"

class BrandAdmin(admin.ModelAdmin):
  list_display = ("id_brand", "nume", "site_oficial", "email_contact")
  #Lab 4 - Task admin - ex 3
  search_fields = ("nume", "=id_brand")
  search_help_text = "Cautati dupa numele sau ID-ul brandului!"
  #Lab 4 - Task admin - ex 7
  fieldsets = (
    ("Informatii principale", {
      "fields": ("nume",),
    }),
    ("Informatii aditionale", {
      "fields": ("descriere", "site_oficial", "email_contact"),
      "classes": ("collapse",),
    }),
  )

class CategorieAdmin(admin.ModelAdmin):
  list_display = ("id_categorie", "nume", "culoare", "este_activa")
  #Lab 4 - Task admin - ex 3
  search_fields = ("nume", "culoare")
  search_help_text = "Cautati dupa numele sau culoarea categoriei!"

class ProdusAdmin(admin.ModelAdmin):
  # list_display = ("id_produs", "descriere", "brand", "culoare", "material", "sex", "pret", "data_adaugare")
  #Lab 4 - Task admin - ex 1
  list_display = ("id_produs", "descriere", "brand_stilizat", "pret", "culoare", "material", "sex", "imagini",)
  #Lab 4 - Task admin - ex 3
  search_fields = ("brand__nume", "=pret")
  search_help_text = "Cautati dupa numele brandului sau pretul produsului!"
  #Lab 4 - Task admin - ex 4
  ordering = ("pret",)
  #Lab 4 - Task admin - ex 5
  list_filter = ("brand", "sex")
  #Lab 4 - Task admin - ex 6
  list_per_page = 5
  #Lab 4 - Task admin - ex 2
  @admin.display(description="Brand")
  def brand_stilizat(self, obj):
    return format_html('<strong style="color: purple;">{}</strong>', obj.brand,)
  #Lab 4 - Task admin - ex 10
  actions = ("aplica_reducere", "exporta_csv")
  @admin.action(description="Aplica o reducere de 10%%")
  def aplica_reducere(self, request, queryset):
    for produs in queryset:
      produs.pret = produs.pret * Decimal("0.90")
      produs.save()
  @admin.action(description="Exporta produsele selectate in CSV")
  def exporta_csv(self, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="produse.csv"'
    writer = csv.writer(response)
    writer.writerow(["ID", "Descriere", "Brand", "Pret", "Culoare", "Material", "Sex"])
    for produs in queryset:
      writer.writerow([produs.id_produs, produs.descriere, produs.brand, produs.pret, produs.culoare, produs.material, produs.sex,])
    return response

class OfertaAdmin(admin.ModelAdmin):
  list_display = ("id_oferta", "tip", "discount", "data_inceput", "data_final")
  #Lab 4 - Task admin - ex 3
  search_fields = ("=data_inceput", "=discount")
  search_help_text = "Cautati dupa data de inceput (AAAA-LL-ZZ) sau discountul ofertei!"

class EvenimentAdmin(admin.ModelAdmin):
  list_display = ("id_eveniment", "nume", "data_incepere", "data_final")
  #Lab 4 - Task admin - ex 3
  search_fields = ("=data_incepere", "nume")
  search_help_text = "Cautati dupa data de incepere (AAAA-LL-ZZ) sau numele evenimentului!"

class LotProdusAdmin(admin.ModelAdmin):
  list_display = ("id_lot", "produs", "cantitate", "cost", "data_intrare")
  #Lab 4 - Task admin - ex 3
  search_fields = ("=cantitate", "=data_intrare")
  search_help_text = "Cautati dupa cantitatea sau data intrarii (AAAA-LL-ZZ) produselor din lot!"

admin.site.register(Brand, BrandAdmin)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Produs, ProdusAdmin)
admin.site.register(Oferta, OfertaAdmin)
admin.site.register(Eveniment, EvenimentAdmin)
admin.site.register(LotProdus, LotProdusAdmin)


#Lab 6 - Task - ex 2
class UtilizatorAdmin(UserAdmin):
  list_display = ("id", "username", "email", "nume", "telefon", "is_staff")
  readonly_fields = ("data_inregistrare",)
  fieldsets = UserAdmin.fieldsets + (
      ("Date suplimentare", {
          "fields": (
              "nume", "telefon", "tara", "oras",
              "strada", "data_inregistrare"
          )
        }
      ),
  )

class ProfilAdmin(admin.ModelAdmin):
  list_display = ("id_profil", "utilizator", "judet", "cod_postal")

class AngajatAdmin(admin.ModelAdmin):
  list_display = ("id_angajat", "utilizator", "departament", "functie", "data_angajare", "salariu", "activ")

class DepartamentAdmin(admin.ModelAdmin):
  list_display = ("id_departament", "nume", "email", "sef")

class FavoritAdmin(admin.ModelAdmin):
  list_display = ("id_favorit", "utilizator", "data_adaugare", "redus")

class ReviewAdmin(admin.ModelAdmin):
  list_display = ("id_review", "utilizator", "produs", "nota", "data_publicare")

class VoucherAdmin(admin.ModelAdmin):
  list_display = ("id_voucher", "cod", "valoare")

class ComandaAdmin(admin.ModelAdmin):
  list_display = ("id_comanda", "utilizator", "data_plasare", "status", "metoda_plata", "curier")

class ComandaProdusAdmin(admin.ModelAdmin):
  list_display = ("comanda", "produs", "cantitate", "pret_unitar")

admin.site.register(Utilizator, UtilizatorAdmin)
admin.site.register(Profil, ProfilAdmin)
admin.site.register(Angajat, AngajatAdmin)
admin.site.register(Departament, DepartamentAdmin)
admin.site.register(Favorit, FavoritAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Voucher, VoucherAdmin)
admin.site.register(Comanda, ComandaAdmin)
admin.site.register(ComandaProdus, ComandaProdusAdmin)





