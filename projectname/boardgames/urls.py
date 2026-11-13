from django.urls import path

from . import views

urlpatterns = [
    path('gry/', views.index, name='boardgames_index'),
    path('api/gry/', views.game_list, name='boardgames_api'),
]
