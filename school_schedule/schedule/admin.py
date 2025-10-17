from django.contrib import admin
from .models import LessonSchedule, ITCubeSchedule, ExtraClassesSchedule

admin.site.register(LessonSchedule)
admin.site.register(ITCubeSchedule)
admin.site.register(ExtraClassesSchedule)
