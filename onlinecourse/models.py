from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    pub_date = models.DateField(default=timezone.now)

    def __str__(self):
        return self.name


class Question(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )
    question_text = models.CharField(max_length=500)
    grade = models.FloatField()

    def __str__(self):
        return self.question_text


class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )
    choice_text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.choice_text


class Submission(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )
    choices = models.ManyToManyField(Choice)
    score = models.FloatField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.course.name}"
