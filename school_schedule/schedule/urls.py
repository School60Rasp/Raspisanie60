from django.urls import path
from . import views


app_name = 'schedule'
urlpatterns = [
    # Просмотр расписаний
    path('lessons/', views.lesson_schedule_list, name='lesson_schedule'),
    path('lessons/upload/', views.upload_lesson_schedule, name='upload_lesson_schedule'),
    path('itcube/', views.itcube_schedule_view, name='itcube_schedule'),
    path('extraclasses/', views.extra_classes_schedule_view, name='extra_classes_schedule'),

    
    path('itcube/upload/', views.upload_itcube_schedule, name='upload_itcube_schedule'),
    path('extraclasses/upload/', views.upload_extra_classes_schedule, name='upload_extra_classes_schedule'),
]
