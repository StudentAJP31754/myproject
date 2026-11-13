from django.db import models


class BoardGame(models.Model):
    CATEGORY_CHOICES = [
        ('strategy', 'Strategiczna'),
        ('party', 'Imprezowa'),
        ('family', 'Rodzinna'),
        ('card', 'Karciana'),
        ('cooperative', 'Kooperacyjna'),
    ]

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='family')
    description = models.TextField(blank=True)
    min_players = models.PositiveSmallIntegerField(default=1)
    max_players = models.PositiveSmallIntegerField(default=4)
    playtime_minutes = models.PositiveSmallIntegerField(default=30)
    is_available = models.BooleanField(default=True)
    added_on = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'category_display': self.get_category_display(),
            'description': self.description,
            'min_players': self.min_players,
            'max_players': self.max_players,
            'playtime_minutes': self.playtime_minutes,
            'is_available': self.is_available,
            'added_on': self.added_on.isoformat(),
        }
