from django.urls import path
from . import views

urlpatterns = [
    path('', views.lessons_list, name='lessons_list'),
    path('<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
    path('<int:lesson_id>/quiz/', views.take_quiz, name='take_quiz'),
]
