# File: rules/models.py
from django.db import models

class RuleCategory(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name_plural = "Rule Categories"
        ordering = ['order']
    
    def __str__(self):
        return self.title

class Rule(models.Model):
    category = models.ForeignKey(RuleCategory, on_delete=models.CASCADE, related_name='rules')
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='rule_images/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title