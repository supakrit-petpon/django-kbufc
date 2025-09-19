from django.apps import AppConfig


class AppMatchsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app_matchs'
    verbose_name = 'การจัดการแมตช์'

    def ready(self):
        import app_matchs.signals
