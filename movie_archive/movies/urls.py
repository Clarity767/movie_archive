from django.urls import path

from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('author/', views.author, name='author'),

    path('movies/', views.movies, name='movies'),
    path('movies/add/', views.add_movie, name='add_movie'),
    path('movies/<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),
    path('movies/<int:pk>/edit/', views.MovieUpdateView.as_view(), name='movie_edit'),
    path('movies/<int:pk>/delete/', views.MovieDeleteView.as_view(), name='movie_delete'),

    path('messages/<int:movie_id>/comment/add/', views.add_comment, name='add_comment'),
    path('messages/comment/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),

    path('movies/register/', views.register_view, name='register'),
    path('movies/login/', views.login_view, name='login'),
    path('movies/logout/', views.logout_view, name='logout'),
    path("messages/", views.messages_list, name="messages_list"),
    path("messages/<str:username>/", views.message_thread, name="message_thread"),
    path('movies/profile/', views.profile_view, name='profile'),

    path("game/", views.game_view, name="game"),
    path("game/save-score/", views.save_score_view, name="save_score"),
    path("leaderboard/", views.leaderboard_view, name="leaderboard"),
]