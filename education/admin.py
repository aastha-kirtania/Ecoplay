from django.contrib import admin
from .models import Lesson, Quiz, CompletedLesson

admin.site.register(Lesson)
admin.site.register(Quiz)
admin.site.register(CompletedLesson)
