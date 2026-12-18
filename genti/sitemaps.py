# Lab 9 - Task 1
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Brand, Categorie, Oferta, Eveniment

class BrandSitemap(Sitemap):
  changefreq = "monthly"
  priority = 0.6
  def items(self):
    return Brand.objects.all()

class CategorieSitemap(Sitemap):
  changefreq = "monthly"
  priority = 0.7
  def items(self):
    return Categorie.objects.all()

class OfertaSitemap(Sitemap):
  changefreq = "weekly"
  priority = 0.8
  def items(self):
    return Oferta.objects.all()

class EvenimentSitemap(Sitemap):
  changefreq = "weekly"
  priority = 0.7
  def items(self):
    return Eveniment.objects.all()

class VederiStaticeSitemap(Sitemap):
  changefreq = "monthly"
  priority = 0.5
  def items(self):
    return [
      "index",
      "despre",
      "produse",
      "categorii",
      "oferte",
      "istoric",
      "contact",
    ]
  def location(self, item):
    return reverse(item)