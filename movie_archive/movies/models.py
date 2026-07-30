from django.conf import settings
from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    year = models.IntegerField()
    poster = models.ImageField(upload_to='posters/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='comments',
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments',
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author} → {self.movie} ({self.created_at:%Y-%m-%d %H:%M})'


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    avatar_color = models.CharField(max_length=7, default='#000000')

    def __str__(self):
        return f"Профіль {self.user.username}"

    def get_initials(self):
        fn = self.user.first_name
        ln = self.user.last_name
        if fn and ln:
            return f"{fn[0].upper()}{ln[0].upper()}"
        return self.user.username[:2].upper() if self.user.username else "NA"


class Message(models.Model):
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_messages',
    )
    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='received_messages',
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.sender} → {self.recipient}: {self.text[:30]}'



class Score(models.Model):

    player_name = models.CharField(max_length=50, verbose_name="Ім'я гравця")
    game_name = models.CharField(max_length=50, default="reaction", verbose_name="Назва гри")
    score = models.IntegerField(verbose_name="Результат (мс)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
 
    class Meta:
        ordering = ["score"]  
        verbose_name = "Результат"
        verbose_name_plural = "Результати"
 
    def __str__(self):
        return f"{self.player_name} — {self.score} мс ({self.game_name})"
 