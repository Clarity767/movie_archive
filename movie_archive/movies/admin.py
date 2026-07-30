from django.contrib import admin
from .models import Movie, Comment, Profile, Score

admin.site.register(Movie)

admin.site.register(Comment)
admin.site.register(Profile)
admin.site.register(Score)