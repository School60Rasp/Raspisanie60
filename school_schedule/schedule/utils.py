import pandas as pd
from .models import LessonSchedule, ITCubeSchedule, ExtraClassesSchedule

import pandas as pd
from .models import LessonSchedule

import math

def load_lesson_schedule(file):
    """
    Загружает Excel-файл с расписанием уроков.
    Ожидаемая структура: День | № | Время | Класс | Предмет | Кабинет | ...
    """
    df = pd.read_excel(file, header=None)
    current_day = None

    for idx, row in df.iterrows():
        first_col = str(row[0]).strip()
        if first_col and first_col.lower() != 'nan':
            current_day = first_col

        lesson_number = str(row[1]).strip() if len(row) > 1 else ''
        time_range = str(row[2]).strip() if len(row) > 2 else ''
        start_time = time_range.split('-')[0].strip() if '-' in time_range else time_range

        # Блоки по 3 колонки: класс | предмет | кабинет
        i = 3
        while i + 2 < len(row):
            class_name = row[i]
            subject = row[i+1]
            classroom = row[i+2]

            # Пропускаем пустые или nan
            if isinstance(class_name, float) and math.isnan(class_name):
                i += 3
                continue
            if isinstance(subject, float) and math.isnan(subject):
                i += 3
                continue

            class_name = str(class_name).strip()
            subject = str(subject).strip()
            classroom = '' if isinstance(classroom, float) and math.isnan(classroom) else str(classroom).strip()

            LessonSchedule.objects.create(
                day_of_week=current_day or '',
                lesson_number=lesson_number,
                time=start_time,
                class_name=class_name,
                subject=subject,
                teacher='',  # оставляем пустым
                classroom=classroom
            )
            i += 3

def load_itcube_schedule(file):
    df = pd.read_excel(file)
    for _, row in df.iterrows():
        ITCubeSchedule.objects.create(
            day_of_week=row['День'],
            time=row['Время'],
            course_name=row['Курс'],
            instructor=row['Преподаватель'],
            room=row['Кабинет']
        )

def load_extra_classes_schedule(file):
    df = pd.read_excel(file)
    for _, row in df.iterrows():
        ExtraClassesSchedule.objects.create(
            day_of_week=row['День'],
            time=row['Время'],
            activity_name=row['Название'],
            instructor=row['Преподаватель'],
            location=row['Место']
        )
