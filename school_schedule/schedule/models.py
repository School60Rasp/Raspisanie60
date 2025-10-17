from django.db import models

class LessonSchedule(models.Model):
    day_of_week = models.CharField("День недели", max_length=20)
    lesson_number = models.CharField("№ урока", max_length=5)
    time = models.CharField("Время", max_length=10)
    class_name = models.CharField("Класс", max_length=10)
    subject = models.CharField("Предмет", max_length=100)
    teacher = models.CharField("Учитель", max_length=100, blank=True)
    classroom = models.CharField("Кабинет", max_length=500, blank=True)

    def __str__(self):
        return f"{self.day_of_week} {self.class_name} {self.lesson_number}: {self.subject}"
    
    def clear_old_schedule():
        """
        Удаляет все записи из таблицы расписания.
        """
        LessonSchedule.objects.all().delete()

class ITCubeSchedule(models.Model):
    day_of_week = models.CharField(max_length=20)
    time = models.TimeField()
    course_name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)
    room = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.day_of_week} {self.time} {self.course_name}"

class ExtraClassesSchedule(models.Model):
    day_of_week = models.CharField(max_length=20)
    time = models.TimeField()
    activity_name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)
    location = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.day_of_week} {self.time} {self.activity_name}"
