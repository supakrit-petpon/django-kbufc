from django.apps import AppConfig


class AppGeneralConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app_general'
    verbose_name = 'การจัดการทั่วไป'

    def ready(self):
        import app_general.signals
