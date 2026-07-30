from django.apps import AppConfig
from django.dispatch import receiver
from django.db.models.signals import post_save


class GameAppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "movies"
    verbose_name = "Гра та таблиця лідерів"

    def ready(self):

        from .models import Score
        @receiver(post_save, sender=Score)
        def on_score_created(sender, instance, created, **kwargs):
            if created:
                print(f"Новий результат: {instance.player_name} — {instance.score} мс")