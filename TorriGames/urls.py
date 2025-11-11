from django.urls import path
from . import views
from TorriGames.views import TorriGames
urlpatterns = [
   
    path('', TorriGames),
   path('agregar/', views.agregar_juegos, name='agregar_juegos'),

]