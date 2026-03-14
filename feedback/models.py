from django.db import models
from django.contrib.auth.models import User


class Feedback(models.Model):

    student_name = models.CharField(max_length=200)

    course_name = models.CharField(max_length=200)

    message = models.TextField()

    rating = models.PositiveIntegerField()

    submitted_date = models.DateTimeField(auto_now_add=True)

    owner = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return self.student_name

