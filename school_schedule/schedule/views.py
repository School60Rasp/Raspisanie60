from django.shortcuts import render, redirect
from .forms import UploadFileForm
from .utils import load_lesson_schedule, load_itcube_schedule, load_extra_classes_schedule
from .models import LessonSchedule, ITCubeSchedule, ExtraClassesSchedule

# =========================
# Просмотр расписаний
# =========================

def lesson_schedule_list(request):
    schedules = LessonSchedule.objects.all().order_by('day_of_week', 'time', 'class_name')
    return render(request, 'lessons.html', {'schedules': schedules})

def itcube_schedule_view(request):
    schedules = ITCubeSchedule.objects.all()
    return render(request, 'itcube.html', {'schedules': schedules})

def extra_classes_schedule_view(request):
    schedules = ExtraClassesSchedule.objects.all()
    return render(request, 'extraclasses.html', {'schedules': schedules})

# =========================
# Загрузка Excel
# =========================
def clear_old_schedule():
    """
    Удаляет все записи из таблицы расписания.
    """
    LessonSchedule.objects.all().delete()
def upload_lesson_schedule(request):
    if request.method == 'POST' and request.FILES.get('file'):
        # Удаляем старое расписание полностью
        clear_old_schedule()
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            load_lesson_schedule(request.FILES['file'])
            return redirect('schedule:lesson_schedule')
    else:
        form = UploadFileForm()
    return render(request, 'upload.html', {'form': form, 'title': 'Уроки'})

def upload_itcube_schedule(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            load_itcube_schedule(request.FILES['file'])
            return redirect('itcube_schedule')
    else:
        form = UploadFileForm()
    return render(request, 'upload.html', {'form': form, 'title': 'IT-Cube'})

def upload_extra_classes_schedule(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            load_extra_classes_schedule(request.FILES['file'])
            return redirect('extra_classes_schedule')
    else:
        form = UploadFileForm()
    return render(request, 'upload.html', {'form': form, 'title': 'Доп. занятия'})
