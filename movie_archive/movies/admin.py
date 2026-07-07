from django.contrib import admin
from .models import Movie, Comment, Profile

admin.site.register(Movie)

admin.site.register(Comment)
admin.site.register(Profile)