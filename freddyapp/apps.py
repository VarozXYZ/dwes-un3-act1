from django.apps import AppConfig


class FreddyappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'freddyapp'
    
    def ready(self):
        import freddyapp.signals