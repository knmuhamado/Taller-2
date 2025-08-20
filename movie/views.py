import matplotlib.pyplot as plt
import matplotlib
import io
import base64
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .models import Movie

def home(request):
    searchTerm = request.GET.get('searchMovie')
    if searchTerm: 
        movies = Movie.objects.filter(title__icontains=searchTerm)
    else:
        movies = Movie.objects.all()
    return render(request, 'home.html', {'searchTerm': searchTerm, 'movies': movies})

def about(request):
    return render(request, 'about.html')

# FUNCIÓN SIGNUP CORREGIDA - solo para mailing list
def signup(request):
    email = request.GET.get('email')
    # Aquí puedes agregar lógica para guardar el email en tu base de datos
    return render(request, 'signup.html', {'email': email})
def statistics_year_view(request):
    """Gráfica de películas por año"""
    matplotlib.use('Agg')
    years = Movie.objects.values_list('year', flat=True).distinct().order_by('year')
    movie_counts_by_year = {}
    
    for year in years: 
        if year: 
            movies_in_year = Movie.objects.filter(year=year)
        else:
            movies_in_year = Movie.objects.filter(year__isnull=True)
            year = "None"
        count = movies_in_year.count()
        movie_counts_by_year[year] = count
    
    # Crear la gráfica de barras
    bar_width = 0.5
    bar_positions = range(len(movie_counts_by_year))
    
    plt.figure(figsize=(10, 6))
    plt.bar(bar_positions, movie_counts_by_year.values(), width=bar_width, align='center', color='skyblue')
    plt.title('Movies per Year')
    plt.xlabel('Year')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, movie_counts_by_year.keys(), rotation=90)
    plt.subplots_adjust(bottom=0.3)
    
    # Guardar y convertir la gráfica
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    
    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png).decode('utf-8')
    
    return render(request, 'statistics.html', {
        'graphic': graphic,
        'title': 'Movies per Year',
        'chart_type': 'year'
    })

def statistics_genre_view(request):
    """Gráfica de películas por género (solo primer género)"""
    matplotlib.use('Agg')
    all_movies = Movie.objects.all()
    movie_counts_by_genre = {}
    
    for movie in all_movies:
        if movie.genre and movie.genre.strip():
            # Tomar solo el primer género (separado por coma si hay múltiples)
            first_genre = movie.genre.split(',')[0].strip()
            
            if first_genre in movie_counts_by_genre:
                movie_counts_by_genre[first_genre] += 1
            else:
                movie_counts_by_genre[first_genre] = 1
        else:
            # Películas sin género
            if "No Genre" in movie_counts_by_genre:
                movie_counts_by_genre["No Genre"] += 1
            else:
                movie_counts_by_genre["No Genre"] = 1
    
    # Ordenar géneros por cantidad (descendente)
    sorted_genres = sorted(movie_counts_by_genre.items(), key=lambda x: x[1], reverse=True)
    genres = [genre[0] for genre in sorted_genres]
    counts = [genre[1] for genre in sorted_genres]
    
    # Crear la gráfica
    plt.figure(figsize=(12, 6))
    bar_positions = range(len(genres))
    plt.bar(bar_positions, counts, width=0.6, align='center', color='lightcoral')
    plt.title('Movies per Genre (First Genre Only)')
    plt.xlabel('Genre')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, genres, rotation=90)
    plt.subplots_adjust(bottom=0.3)
    
    # Guardar y convertir la gráfica
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    
    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png).decode('utf-8')
    
    return render(request, 'statistics.html', {
        'graphic': graphic,
        'title': 'Movies per Genre',
        'chart_type': 'genre'
    })

