from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Challenge, Submission
from core.models import User

@login_required
def challenges_list(request):
    challenges = Challenge.objects.filter(is_active=True)
    submitted_challenge_ids = Submission.objects.filter(user=request.user).exclude(status='rejected').values_list('challenge_id', flat=True)
    return render(request, 'gamification/challenges.html', {'challenges': challenges, 'submitted_ids': submitted_challenge_ids})

@login_required
def submit_challenge(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)
    
    # Check if a pending or approved submission already exists
    existing = Submission.objects.filter(user=request.user, challenge=challenge).exclude(status='rejected').first()
    if existing:
        messages.warning(request, 'You have already submitted this challenge.')
        return redirect('challenges_list')

    if request.method == 'POST':
        proof_text = request.POST.get('proof_text')
        proof_image = request.FILES.get('proof_image')
        
        Submission.objects.create(
            user=request.user,
            challenge=challenge,
            proof_text=proof_text,
            proof_image=proof_image
        )
        messages.success(request, 'Challenge submitted! Waiting for teacher approval.')
        return redirect('dashboard')
        
    return render(request, 'gamification/submit_challenge.html', {'challenge': challenge})

@login_required
def review_submissions(request):
    if request.user.role != 'teacher':
        messages.error(request, 'Unauthorized access.')
        return redirect('dashboard')
        
    submissions = Submission.objects.filter(user__school_name=request.user.school_name, status='pending')
    return render(request, 'gamification/review_submissions.html', {'submissions': submissions})

@login_required
def handle_submission(request, submission_id, action):
    if request.user.role != 'teacher':
        return redirect('dashboard')
        
    submission = get_object_or_404(Submission, id=submission_id, user__school_name=request.user.school_name)
    
    if action == 'approve':
        submission.status = 'approved'
        submission.reviewed_by = request.user
        submission.save()
        
        # Award points
        student = submission.user
        student.eco_points += submission.challenge.points_reward
        student.save()
        messages.success(request, f'Submission approved. {submission.challenge.points_reward} points awarded to {student.username}.')
        
    elif action == 'reject':
        submission.status = 'rejected'
        submission.reviewed_by = request.user
        submission.save()
        messages.info(request, 'Submission rejected.')
        
    return redirect('review_submissions')

@login_required
def games_list(request):
    return render(request, 'gamification/games_list.html')

@login_required
def play_sorting_game(request):
    return render(request, 'gamification/sorting_game.html')

@login_required
def sorting_game_reward(request):
    request.user.eco_points += 20
    request.user.save()
    messages.success(request, 'Awesome! You earned 20 Eco-Points for sorting waste correctly!')
    return redirect('games_list')

@login_required
def play_carbon_dash(request):
    return render(request, 'gamification/carbon_dash.html')

@login_required
def carbon_dash_reward(request):
    request.user.eco_points += 50
    request.user.save()
    messages.success(request, 'Incredible run! You earned 50 Eco-Points in Carbon Dash!')
    return redirect('games_list')

@login_required
def play_eco_quiz_master(request):
    return render(request, 'gamification/eco_quiz_master.html')

@login_required
def eco_quiz_master_reward(request):
    request.user.eco_points += 30
    request.user.save()
    messages.success(request, 'Brilliant! You earned 30 Eco-Points in the Eco Quiz Master!')
    return redirect('games_list')

@login_required
def play_ocean_cleanup(request):
    return render(request, 'gamification/ocean_cleanup.html')

@login_required
def ocean_cleanup_reward(request):
    request.user.eco_points += 40
    request.user.save()
    messages.success(request, 'Fantastic! You earned 40 Eco-Points in Ocean Cleanup!')
    return redirect('games_list')


