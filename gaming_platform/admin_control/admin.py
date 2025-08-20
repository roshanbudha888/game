# File: admin_control/admin.py
from django.contrib import admin
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import path
from django.shortcuts import render
from django.db.models import Sum, Count
from payments.models import Transaction
from games.models import GameSession, Game
from users.models import User
import datetime

@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'balance', 'is_active', 'date_joined')
    search_fields = ('username', 'email')
    list_filter = ('is_active', 'is_staff', 'is_superuser')
    ordering = ('-date_joined',)

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'min_players', 'max_players', 'created_at')
    search_fields = ('title',)
    ordering = ('-created_at',)

@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = ('game', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'game')
    date_hierarchy = 'start_time'
    ordering = ('-start_time',)

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'transaction_type', 'amount', 'timestamp', 'counterparty')
    list_filter = ('transaction_type',)
    date_hierarchy = 'timestamp'
    search_fields = ('user__username', 'description')
    ordering = ('-timestamp',)
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('financial-summary/', self.admin_site.admin_view(self.financial_summary)), 
            path('game-analytics/', self.admin_site.admin_view(self.game_analytics)),
              ]
        return custom_urls + urls
    
    def financial_summary(self, request):
        # Calculate financial metrics
        today = datetime.date.today()
        last_week = today - datetime.timedelta(days=7)
        last_month = today - datetime.timedelta(days=30)
        
        context = {
            'total_deposits': Transaction.objects.filter(
                transaction_type='deposit'
            ).aggregate(total=Sum('amount'))['total'] or 0,
            'total_withdrawals': Transaction.objects.filter(
                transaction_type='withdrawal'
            ).aggregate(total=Sum('amount'))['total'] or 0,
            'total_wins': Transaction.objects.filter(
                transaction_type='win'
            ).aggregate(total=Sum('amount'))['total'] or 0,
            'total_losses': Transaction.objects.filter(
                transaction_type='loss'
            ).aggregate(total=Sum('amount'))['total'] or 0,
            'weekly_deposits': Transaction.objects.filter(
                transaction_type='deposit',
                timestamp__date__gte=last_week
            ).aggregate(total=Sum('amount'))['total'] or 0,
            'monthly_deposits': Transaction.objects.filter(
                transaction_type='deposit',
                timestamp__date__gte=last_month
            ).aggregate(total=Sum('amount'))['total'] or 0,
        }
        return render(request, 'admin/financial_summary.html', context)
    
    def game_analytics(self, request):
        # Game session analytics
        active_sessions = GameSession.objects.filter(status='active').count()
        completed_sessions = GameSession.objects.filter(status='completed').count()
        
        # Popular games
        popular_games = Game.objects.annotate(
            session_count=Count('gamesession')
        ).order_by('-session_count')[:5]
        
        context = {
            'active_sessions': active_sessions,
            'completed_sessions': completed_sessions,
            'popular_games': popular_games,
        }
        return render(request, 'admin/game_analytics.html', context)

# Custom admin site
class CustomAdminSite(admin.AdminSite):
    site_header = "Gaming Platform Admin"
    site_title = "Admin Portal"
    index_title = "Welcome to Gaming Platform Admin"
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.admin_dashboard)), 
        ]
        return custom_urls + urls
    
    def admin_dashboard(self, request):
        # Admin dashboard with key metrics
        total_users = User.objects.count()
        total_transactions = Transaction.objects.count()
        total_games = Game.objects.count()
        active_support_rooms = SupportRoom.objects.filter(is_active=True).count()
        
        # Recent transactions
        recent_transactions = Transaction.objects.order_by('-timestamp')[:10]
        
        # Recent game sessions
        recent_sessions = GameSession.objects.order_by('-start_time')[:10]
        
        context = {
            'total_users': total_users,
            'total_transactions': total_transactions,
            'total_games': total_games,
            'active_support_rooms': active_support_rooms,
            'recent_transactions': recent_transactions,
            'recent_sessions': recent_sessions,
        }
        return render(request, 'admin/admin_dashboard.html', context)

custom_admin_site = CustomAdminSite(name='custom_admin')

# Register models with custom admin site
custom_admin_site.register(User, CustomUserAdmin)
custom_admin_site.register(Game, GameAdmin)
custom_admin_site.register(GameSession, GameSessionAdmin)
custom_admin_site.register(Transaction, TransactionAdmin),