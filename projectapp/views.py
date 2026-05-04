from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Note

def index(request):
    if request.method == 'POST':
        a = request.POST.get('username')
        b = request.POST.get('password')

        user = authenticate(request, username=a, password=b)

        if user is not None:
            login(request, user)
            return redirect('notes')
        else:
            return render(request, 'index.html', {'error': 'Invalid username or password'})

    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        a = request.POST.get('username')
        b = request.POST.get('password')

        if User.objects.filter(username=a).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=a, password=b)
        return redirect('index')

    return render(request, 'register.html')


@login_required(login_url='index')
def notes(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            title = request.POST.get('title')
            content = request.POST.get('content')
            Note.objects.create(user=request.user, title=title, content=content)
            
        elif action == 'delete':
            note_id = request.POST.get('note_id')
            Note.objects.filter(id=note_id, user=request.user).delete()
            
        elif action == 'update':
            note_id = request.POST.get('note_id')
            title = request.POST.get('title')
            content = request.POST.get('content')
            Note.objects.filter(id=note_id, user=request.user).update(title=title, content=content)
            
        return redirect('notes')

    user_notes = Note.objects.filter(user=request.user).order_by('-updated_at')
    return render(request, 'notes.html', {'notes': user_notes})

def logout_view(request):
    logout(request)
    return redirect('index')