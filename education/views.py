from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Lesson, Quiz, CompletedLesson

@login_required
def lessons_list(request):
    lessons = Lesson.objects.all()
    completed = request.user.completed_lessons.values_list('lesson_id', flat=True)
    return render(request, 'education/lessons.html', {'lessons': lessons, 'completed': completed})

@login_required
def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    return render(request, 'education/lesson_detail.html', {'lesson': lesson})

@login_required
def take_quiz(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    quizzes = lesson.quizzes.all()
    
    if request.method == 'POST':
        score = 0
        for quiz in quizzes:
            user_answer = request.POST.get(f'quiz_{quiz.id}')
            if user_answer and int(user_answer) == quiz.correct_option:
                score += 1
        
        if score == quizzes.count():
            # Completed successfully
            CompletedLesson.objects.get_or_create(user=request.user, lesson=lesson)
            request.user.eco_points += lesson.points_awarded
            request.user.save()
            messages.success(request, f'Perfect! You earned {lesson.points_awarded} points.')
            return redirect('lessons_list')
        else:
            messages.error(request, 'Some answers were incorrect. Try again!')
            
    return render(request, 'education/quiz.html', {'lesson': lesson, 'quizzes': quizzes})
