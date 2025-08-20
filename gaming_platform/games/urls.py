from . import views
from django.urls import path

urlpatterns = [
    path('games/',views.games,name='games'),
]
