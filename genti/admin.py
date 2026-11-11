from django.contrib import admin
from .models import Produs, Brand, Categorie, Oferta, Eveniment, LotProdus

class BrandAdmin(admin.ModelAdmin):
  list_display = ("id_brand", "nume", "site_oficial", "email_contact")
class CategorieAdmin(admin.ModelAdmin):
  list_display = ("id_categorie", "nume", "culoare", "este_activa")
class ProdusAdmin(admin.ModelAdmin):
  list_display = ("id_produs", "descriere", "brand", "culoare", "material", "sex", "pret", "data_adaugare")
class OfertaAdmin(admin.ModelAdmin):
  list_display = ("id_oferta", "tip", "discount", "data_inceput", "data_final")
class EvenimentAdmin(admin.ModelAdmin):
  list_display = ("id_eveniment", "nume", "data_incepere", "data_final")
class LotProdusAdmin(admin.ModelAdmin):
  list_display = ("id_lot", "produs", "cantitate", "cost", "data_intrare")

admin.site.register(Brand, BrandAdmin)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Produs, ProdusAdmin)
admin.site.register(Oferta, OfertaAdmin)
admin.site.register(Eveniment, EvenimentAdmin)
admin.site.register(LotProdus, LotProdusAdmin)





