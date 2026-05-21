from django.urls import path
from . import views

urlpatterns = [
    path('challenges/', views.challenges_list, name='challenges_list'),
    path('challenge/<int:challenge_id>/submit/', views.submit_challenge, name='submit_challenge'),
    path('teacher/submissions/', views.review_submissions, name='review_submissions'),
    path('teacher/submissions/<int:submission_id>/<str:action>/', views.handle_submission, name='handle_submission'),
    path('games/', views.games_list, name='games_list'),
    path('games/sorting/', views.play_sorting_game, name='play_sorting_game'),
    path('games/sorting/reward/', views.sorting_game_reward, name='sorting_game_reward'),
    path('games/carbon_dash/', views.play_carbon_dash, name='play_carbon_dash'),
    path('games/carbon_dash/reward/', views.carbon_dash_reward, name='carbon_dash_reward'),
    path('games/eco_quiz_master/', views.play_eco_quiz_master, name='play_eco_quiz_master'),
    path('games/eco_quiz_master/reward/', views.eco_quiz_master_reward, name='eco_quiz_master_reward'),
    path('games/ocean_cleanup/', views.play_ocean_cleanup, name='play_ocean_cleanup'),
    path('games/ocean_cleanup/reward/', views.ocean_cleanup_reward, name='ocean_cleanup_reward'),
]
