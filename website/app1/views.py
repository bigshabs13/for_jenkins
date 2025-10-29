from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Movie


def index(request):
    return render(request, 'index.html')


from django import forms


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_date', 'duration_minutes']

def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'index.html')
    else:
        form = MovieForm()
    movies = Movie.objects.all()
    return render(request, 'add_movie.html', {'form': form, 'movies': movies})

def get_all_movies(request):
    movies = Movie.objects.all()
    return render(request, 'movies.html', {'movies': movies})

def delete_movie(request, movie_id):
    movie = Movie.objects.get(id=movie_id)
    movie.delete()
    return render(request, 'index.html')

def edit_movie(request, movie_id):
    movie = Movie.objects.get(id=movie_id)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return render(request, 'index.html')
    else:
        form = MovieForm(instance=movie)
    return render(request, 'edit_movie.html', {'form': form, 'movie': movie})
