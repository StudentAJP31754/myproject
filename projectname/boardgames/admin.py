from django.contrib import admin

from .models import BoardGame


@admin.register(BoardGame)
class BoardGameAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'min_players', 'max_players', 'playtime_minutes', 'is_available', 'added_on')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')
