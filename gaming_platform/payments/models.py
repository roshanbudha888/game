# File: payments/models.py
from django.db import models
from users.models import User

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('deposit', 'Deposit'),
        ('withdrawal', 'Withdrawal'),
        ('win', 'Win'),
        ('loss', 'Loss'),
        ('game_fee', 'Game Fee'),
        ('transfer', 'Transfer'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True)
    counterparty = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='counterparty_transactions')
    
    def __str__(self):
        return f"{self.user.username} - {self.transaction_type} - ${self.amount}"