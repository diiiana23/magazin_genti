# Lab 9 - Task 2
import os
import sys
import time
import django
import schedule

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "proiect.settings")
django.setup()

from django.conf import settings
from genti import tasks

def run_scheduler():
    #1 - Stergerea utilizatorilor neconfirmati la fiecare K minute
    schedule.every(
        settings.INTERVAL_STERGERE_UTILIZATORI
    ).minutes.do(tasks.sterge_utilizatori_neconfirmati)

    #2 - Newsletter in ziua si la ora stabilite
    getattr(
        schedule.every(),
        settings.ZI_NEWSLETTER,
    ).at(settings.ORA_NEWSLETTER).do(tasks.trimite_newsletter)

    #3 - Verificarea stocurilor la fiecare M minute
    schedule.every(
        settings.INTERVAL_VERIFICARE_STOC
    ).minutes.do(tasks.verifica_stocuri)

    #4 - Verificarea ofertelor in ziua si la ora stabilite
    getattr(
        schedule.every(),
        settings.ZI_VERIFICARE_OFERTE,
    ).at(settings.ORA_VERIFICARE_OFERTE).do(tasks.verifica_oferte_expirate)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("Scheduler oprit manual.")
        sys.exit()