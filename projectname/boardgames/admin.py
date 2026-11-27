from django.contrib import admin

from .models import BoardGame


@admin.register(BoardGame)
class BoardGameAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'category', 'min_players', 'max_players', 'playtime_minutes',
        'is_available', 'rating', 'condition', 'added_on',
    )
    list_filter = ('category', 'is_available', 'condition')
    list_editable = ('rating', 'condition')
    search_fields = ('name', 'description')
