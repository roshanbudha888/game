# File: games/models.py
from django.db import models
from users.models import User

class Game(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='game_thumbnails/')
    min_players = models.PositiveIntegerField(default=2)
    max_players = models.PositiveIntegerField(default=4)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title

class GameSession(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    players = models.ManyToManyField(User, related_name='game_sessions')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[
        ('waiting', 'Waiting for Players'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], default='waiting')
    result = models.JSONField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.game.title} - {self.start_time.strftime('%Y-%m-%d %H:%M')}"