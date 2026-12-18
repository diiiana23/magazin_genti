# Lab 9 - Task 2
import logging
import random
from datetime import timedelta
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone
from .models import Utilizator, LotProdus, Oferta

logger = logging.getLogger(__name__)

#1 - stergere useri cu email neconfirmat
def sterge_utilizatori_neconfirmati():
    print(f"Task stergere utilizatori executat la {timezone.now()}")
    limita = timezone.now() - timedelta(minutes=settings.VECHIME_UTILIZATOR_NECONFIRMAT)
    utilizatori = Utilizator.objects.filter(
        email_confirmat=False,
        date_joined__lt=limita,
        is_staff=False,
        is_superuser=False,
    )
    for utilizator in utilizatori:
        logger.warning(
            "Utilizatorul %s a fost sters deoarece nu si-a confirmat emailul.",
            utilizator.username,
        )
        utilizator.delete()

#2 - trimiterea newsletterului
def trimite_newsletter():
    print(f"Task newsletter executat la {timezone.now()}")
    limita = timezone.now() - timedelta(minutes=settings.VECHIME_UTILIZATOR_NEWSLETTER)
    utilizatori = Utilizator.objects.filter(
        email_confirmat=True,
        date_joined__lt=limita,
    ).exclude(email="")
    texte = [
        "Descopera noile produse adaugate in magazinul Veloura!",
        "Vezi ofertele disponibile in magazinul Veloura!",
        "Alege geanta potrivita stilului tau din colectia Veloura!",
    ]
    for utilizator in utilizatori:
        continut = random.choice(texte)
        send_mail(
            subject="Newsletter Veloura",
            message=f"Bine te-am regasit, {utilizator.username}! {continut}",
            from_email=None,
            recipient_list=[utilizator.email],
            fail_silently=False,
        )

#3 - verificarea stocurilor mici
def verifica_stocuri():
    print(f"Task verificare stocuri executat la {timezone.now()}")
    loturi = LotProdus.objects.filter(cantitate__lte=settings.LIMITA_STOC)
    for lot in loturi:
        logger.warning(
            "Stoc redus pentru produsul %s: %s bucati.",
            lot.produs,
            lot.cantitate,
        )

#4 - verificarea ofertelor expirate
def verifica_oferte_expirate():
    print(f"Task verificare oferte executat la {timezone.now()}")
    oferte = Oferta.objects.filter(data_final__lt=timezone.localdate())
    for oferta in oferte:
        logger.warning(
            "Oferta %s a expirat la data de %s.",
            oferta,
            oferta.data_final,
        )