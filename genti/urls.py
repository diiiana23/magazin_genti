from django.urls import path, re_path
from . import views
#Lab 9 - Task 1
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from genti.models import Produs
from genti.sitemaps import (
  BrandSitemap,
  CategorieSitemap,
  OfertaSitemap,
  EvenimentSitemap,
  VederiStaticeSitemap,
)

# Lab 9 - Task 1
info_produse = {
  "queryset": Produs.objects.all(),
  "date_field": "data_adaugare",
}
sitemap_produse = GenericSitemap(
  info_produse,
  priority=0.9,
  changefreq="weekly",
)
sitemaps = {
  "produse": sitemap_produse,
  "branduri": BrandSitemap,
  "categorii": CategorieSitemap,
  "oferte": OfertaSitemap,
  "evenimente": EvenimentSitemap,
  "pagini_statice": VederiStaticeSitemap,
}

urlpatterns = [
  path("", views.index, name="index"),    #Lab 1 - ex 2
  path("info", views.info, name="informatii"),    #Lab 1 - ex 2
  path("produse", views.afis_produse, name="produse"),

  path("mesaje", views.afisare_mesaje, name="mesaje"),
  path("redirect", views.redirectionare_index, name="redirectionare"),
  path("log", views.log, name="log_accesari"),    #Lab 2 - Task 1 - ex 1
  #Lab 2 - Task 1 - ex 5
  path("istoric", views.istoric, name="istoric"),
  path("despre", views.despre, name="despre"),
  re_path(r"^accesare(?P<id>\d+)$", views.detalii_accesare, name="detalii_accesare",),  #Lab 2 - Task 1 - ex 5
  #Lab 2 - Task 2 - ex 4
  path("contact", views.contact, name="contact"),
  path("cos", views.cos_virtual, name="cos_virtual"),
  path("categorii", views.categorii, name="categorii"),
  path("oferte", views.oferte, name="oferte"),
  #Lab 6 - Task - ex 3
  path("inregistrare", views.register_view, name="inregistrare"),
  # Lab 6 - Task - ex 4
  path("login", views.custom_login_view, name="login"),
  path("logout", views.custom_logout_view, name="logout"),
  # Lab 6 - Task - ex 5
  path("profil", views.profil_view, name="profil"),
  path("schimbare-parola",views.schimbare_parola_view, name="schimbare_parola",),
  path("modificare-date", views.modificare_date_view, name="modificare_date",),
  # Lab 8 - Task 1
  path("interzis", views.interzis, name="interzis"),
  # Lab 9 - Task 1
  path("produs/<int:id>", views.detalii_produs, name="detalii_produs"),
  path("brand/<int:id>", views.detalii_brand, name="detalii_brand"),
  path("categorie/<int:id>", views.detalii_categorie, name="detalii_categorie"),
  path("oferta/<int:id>", views.detalii_oferta, name="detalii_oferta"),
  path("eveniment/<int:id>", views.detalii_eveniment, name="detalii_eveniment"),
  # Lan 9 - Task 1
  path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap",),
]



