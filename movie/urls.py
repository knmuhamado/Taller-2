from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup, name='signup'),  # Esta es la que falta
    path('statistics/year/', views.statistics_year_view, name='statistics_year'),
    path('statistics/genre/', views.statistics_genre_view, name='statistics_genre'),
]