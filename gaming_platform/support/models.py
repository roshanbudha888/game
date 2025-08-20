# File: support/models.py
from django.db import models
from users.models import User

class SupportRoom(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='support_rooms')
    agent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                             related_name='assigned_rooms', limit_choices_to={'is_staff': True})
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    subject = models.CharField(max_length=200)
    
    def __str__(self):
        return f"Support for {self.user.username} - {self.subject}"

class SupportMessage(models.Model):
    room = models.ForeignKey(SupportRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    image = models.ImageField(upload_to='support_images/', blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Message in {self.room.subject} by {self.sender.username}"