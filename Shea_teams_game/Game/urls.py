from django.urls import path
from . import views

urlpatterns = [
    path('shea_game/',views.shea_game, name='shea_game'),
    path('payment/', views.payment, name='payment'),
    path('rules/', views.rules, name='rules'),
    path('signup/',views.signup , name='signup'),
    path('login/',views.login , name='login'),
    path('logout/',views.logout , name='logout'),
    path('chat/',views.chat , name='chat'),
    path('support/',views.support, name='support'),
]