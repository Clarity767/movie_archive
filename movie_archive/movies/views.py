from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST
import json
from django.contrib.auth.models import User
from .models import Message
from .forms import MessageForm

from .forms import RegisterForm, LoginForm, ProfileForm, MovieForm, CommentForm
from .models import Movie, Comment, Profile, Score

 
GAME_NAME = "reaction"
 

def get_or_create_profile(user):
    profile, created = Profile.objects.get_or_create(user=user)
    return profile




def home(request):
    return render(request, 'movies/home.html')



@login_required
def author(request):
    return render(request, 'movies/author.html')




@login_required
def message_thread(request, username):
    partner = get_object_or_404(User, username=username)

    thread = Message.objects.filter(
        sender__in=[request.user, partner],
        recipient__in=[request.user, partner]
    ).order_by("created_at")

    if request.method == "POST":
        form = MessageForm(request.POST)

        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.recipient = partner
            message.save()

            return redirect("message_thread", username=partner.username)
    else:
        form = MessageForm()

    return render(request, "movies/message_thread.html", {
        "partner": partner,
        "thread": thread,
        "form": form,
    })

@login_required
def messages_list(request):
    dialogs = []

    users = User.objects.exclude(id=request.user.id)

    for user in users:
        last_message = Message.objects.filter(
            sender__in=[request.user, user],
            recipient__in=[request.user, user],
        ).order_by("-created_at").first()

        if last_message:
            dialogs.append({
                "user": user,
                "last_message": last_message,
                "unread_count": Message.objects.filter(
                    sender=user,
                    recipient=request.user,
                    is_read=False,
                ).count(),
            })

    return render(request, "movies/messages_list.html", {
        "dialogs": dialogs,
    })


@login_required
def movies(request):
    movies_list = Movie.objects.order_by('-id')

    return render(request, "movies/movies.html", {
        "movies": movies_list,
    })


class MovieDetailView(LoginRequiredMixin, DetailView):
    model = Movie
    template_name = 'movies/movie_detail.html'
    context_object_name = 'movie'
    login_url = 'login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.select_related(
            'author',
            'author__profile'
        )
        context['comment_form'] = CommentForm()
        return context


@login_required
def add_movie(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Фільм успішно додано.")
            return redirect("movies")

    else:
        form = MovieForm()

    return render(request, "movies/add_movie.html", {
        "form": form,
    })

class MovieUpdateView(LoginRequiredMixin, UpdateView):
    model = Movie
    template_name = 'movies/movie_edit.html'
    fields = [
        'title',
        'director',
        'description',
        'genre',
        'year',
        'poster'
    ]
    login_url = 'login'

    def get_success_url(self):
        return reverse_lazy('movie_detail', kwargs={'pk': self.object.pk})


class MovieDeleteView(LoginRequiredMixin, DeleteView):
    model = Movie
    template_name = 'movies/movie_delete.html'
    success_url = reverse_lazy('movies')
    login_url = 'login'




@login_required
def add_comment(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.movie = movie
            comment.author = request.user
            comment.save()

        else:
            messages.error(request, 'Коментар не може бути порожнім.')

    return redirect('movie_detail', pk=movie.pk)


@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(
        Comment,
        id=comment_id,
        author=request.user
    )

    movie_pk = comment.movie.pk

    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Коментар видалено.')

    return redirect('movie_detail', pk=movie_pk)




def register_view(request):
    if request.user.is_authenticated:
        return redirect('movies')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            get_or_create_profile(user)

            login(request, user)

            messages.success(
                request,
                f'Реєстрація успішна, {user.first_name}!'
            )

            return redirect('movies')

        messages.error(
            request,
            'Будь ласка, виправте помилки у формі.'
        )

    else:
        form = RegisterForm()

    return render(request, 'movies/register.html', {
        'form': form
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('movies')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()

            login(request, user)

            messages.success(
                request,
                f'Вітаємо, {user.first_name}!'
            )

            return redirect('movies')

        messages.error(
            request,
            'Невірний логін або пароль.'
        )

    else:
        form = LoginForm()

    return render(request, 'movies/login.html', {
        'form': form
    })


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'Ви вийшли з системи.')

    return redirect('home')




@login_required
def profile_view(request):
    profile = get_or_create_profile(request.user)

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile,
            user=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Профіль оновлено.')
            return redirect('profile')

    else:
        form = ProfileForm(
            instance=profile,
            user=request.user
        )

    return render(request, 'movies/profile.html', {
        'form': form,
        'profile': profile,
    })





 
def game_view(request):
    return render(request, "movies/game.html")
 
 



def leaderboard_view(request):

    scores = Score.objects.filter(game_name="reaction").order_by('score')[:10]
    return render(request, "movies/leaderboard.html", {"scores": scores})

@require_POST
def save_score_view(request):

    try:
        data = json.loads(request.body.decode('utf-8'))
        player_name = data.get('player_name', 'Анонім').strip()
        score_value = data.get('score')

        if not player_name:
            player_name = 'Анонім'

        if score_value is None:
            return JsonResponse({'status': 'error', 'message': 'Missing score'}, status=400)


        Score.objects.create(
            player_name=player_name,
            score=int(score_value),
            game_name="reaction"
        )
        return JsonResponse({'status': 'success'})
        
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
