from django.contrib import admin
from .models import Challenge, Submission, Badge, UserBadge

admin.site.register(Challenge)
admin.site.register(Submission)
admin.site.register(Badge)
admin.site.register(UserBadge)
