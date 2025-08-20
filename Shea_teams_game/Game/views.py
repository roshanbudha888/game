from django.shortcuts import render

# Create your views here.
def shea_game(request):
    return render(request, 'game.html')
def payment(request):
    return render(request, 'payment.html')
def rules(request):
    return render(request, 'rules.html')
def signup(request):
    return render(request, 'signup.html')
def login(request):
    return render(request, 'login.html')
def chat(request):
    return render(request, 'chat.html')
def logout(request):
    return render(request, 'logout.html')
def support(request):
    return render(request, 'support.html')
