from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from .forms import CustomUserCreationForm
from gamification.models import Submission

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/home.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
            except IntegrityError:
                form.add_error('username', 'A user with that username already exists.')
            else:
                login(request, user)
                messages.success(request, f'Welcome to EcoPlay, {user.username}!')
                return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

@login_required
def dashboard(request):
    if request.user.role == 'teacher':
        pending_submissions = Submission.objects.filter(user__school_name=request.user.school_name, status='pending')
        return render(request, 'core/teacher_dashboard.html', {'submissions': pending_submissions})
    
    # Student Dashboard
    user_submissions = Submission.objects.filter(user=request.user)
    completed_lessons = request.user.completed_lessons.all()
    
    from django.contrib.auth import get_user_model
    User = get_user_model()
    school_leaderboard = User.objects.filter(school_name=request.user.school_name, role='student').order_by('-eco_points')[:5]
    
    context = {
        'submissions': user_submissions,
        'completed_lessons': completed_lessons,
        'leaderboard': school_leaderboard,
        'badges': request.user.badges.all()
    }
    return render(request, 'core/student_dashboard.html', context)
