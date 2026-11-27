import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import BoardGame

VALID_CATEGORIES = {key for key, _ in BoardGame.CATEGORY_CHOICES}
VALID_CONDITIONS = {key for key, _ in BoardGame.CONDITION_CHOICES}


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


@require_POST
def add_game(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {'ok': False, 'error': 'Niepoprawny JSON.'},
            status=400,
        )

    name = str(data.get('name', '')).strip()
    if not name:
        return JsonResponse(
            {'ok': False, 'error': 'Podaj nazwę gry.'},
            status=400,
        )

    category = str(data.get('category', '')).strip()
    if category not in VALID_CATEGORIES:
        return JsonResponse(
            {'ok': False, 'error': 'Wybierz poprawną kategorię gry.'},
            status=400,
        )

    condition = str(data.get('condition', '')).strip()
    if condition not in VALID_CONDITIONS:
        return JsonResponse(
            {'ok': False, 'error': 'Wybierz poprawny stan egzemplarza.'},
            status=400,
        )

    try:
        min_players = int(data.get('min_players', 1))
        max_players = int(data.get('max_players', 1))
        playtime_minutes = int(data.get('playtime_minutes', 0))
    except (TypeError, ValueError):
        return JsonResponse(
            {'ok': False, 'error': 'Liczba graczy i czas gry muszą być liczbami całkowitymi.'},
            status=400,
        )

    if min_players < 1 or max_players < 1 or playtime_minutes < 1:
        return JsonResponse(
            {'ok': False, 'error': 'Liczba graczy i czas gry muszą być większe od zera.'},
            status=400,
        )

    if min_players > max_players:
        return JsonResponse(
            {'ok': False, 'error': 'Minimalna liczba graczy nie może być większa niż maksymalna.'},
            status=400,
        )

    rating_raw = data.get('rating')
    rating = None
    if rating_raw not in (None, ''):
        try:
            rating = int(rating_raw)
        except (TypeError, ValueError):
            return JsonResponse(
                {'ok': False, 'error': 'Ocena musi być liczbą całkowitą od 1 do 10.'},
                status=400,
            )
        if rating < 1 or rating > 10:
            return JsonResponse(
                {'ok': False, 'error': 'Ocena musi być w zakresie od 1 do 10.'},
                status=400,
            )

    description = str(data.get('description', '')).strip()
    is_available = bool(data.get('is_available', True))

    game = BoardGame.objects.create(
        name=name,
        category=category,
        description=description,
        min_players=min_players,
        max_players=max_players,
        playtime_minutes=playtime_minutes,
        is_available=is_available,
        rating=rating,
        condition=condition,
    )

    return JsonResponse(
        {'ok': True, 'item': game.to_dict()},
        status=201,
    )
