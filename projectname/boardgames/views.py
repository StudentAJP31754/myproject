from django.http import JsonResponse
from django.shortcuts import render

from .models import BoardGame


def index(request):
    return render(request, 'boardgames/index.html')


def game_list(request):
    games = BoardGame.objects.all()

    available = request.GET.get('available')
    if available is not None:
        if available.lower() == 'true':
            games = games.filter(is_available=True)
        elif available.lower() == 'false':
            games = games.filter(is_available=False)

    category = request.GET.get('category')
    if category:
        games = games.filter(category=category)

    return JsonResponse({'items': [game.to_dict() for game in games]})
