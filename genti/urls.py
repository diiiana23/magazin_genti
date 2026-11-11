from django.urls import path, re_path
from . import views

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
]


  
