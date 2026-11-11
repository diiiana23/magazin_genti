#Lab 2 - Task 2 - ex 6
from django.conf import settings

def date_firma(request):
  return {
    "date_firma": settings.DATE_FIRMA
  }