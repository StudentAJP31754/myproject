from django.http import JsonResponse
from django.shortcuts import render

from .models import BoardGame


def index(request):
    return render(request, 'boardgames/index.html')


def game_list(request):
    # ORM: order_by - najwyżej oceniane gry na górze listy
    games = BoardGame.objects.all().order_by('-rating', 'name')

    # ORM: filter - zawężenie wyników wg dostępności i kategorii z parametrów URL
    available = request.GET.get('available')
    if available is not None:
        if available.lower() == 'true':
            games = games.filter(is_available=True)
        elif available.lower() == 'false':
            games = games.filter(is_available=False)

    category = request.GET.get('category')
    if category:
        games = games.filter(category=category)

    # ORM: wycinek [:N] - ograniczenie liczby zwracanych rekordów parametrem ?limit=
    limit = request.GET.get('limit')
    if limit is not None and limit.isdigit():
        games = games[:int(limit)]

    # ORM: filter + order_by + first() - wyłonienie jednej, najwyżej ocenianej dostępnej gry
    featured = BoardGame.objects.filter(is_available=True, rating__isnull=False).order_by('-rating').first()

    return JsonResponse({
        'items': [game.to_dict() for game in games],
        'featured': featured.to_dict() if featured else None,
    })
