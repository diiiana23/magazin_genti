from django.apps import AppConfig


class GentiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'genti'

    def ready(self):
        from . import signals
        return super().ready()