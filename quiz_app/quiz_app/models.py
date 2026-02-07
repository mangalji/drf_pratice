from django.db import models

class Quiz(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Question(models.Model):
    quiz = models.ForeignKey(Quiz,max_length = 100,related_name = "questions",on_delete = models.CASCADE)
    text = models.CharField(max_length=100)

    def __str__(self):
        return self.text

class Answer(models.Model):
    question = models.ForeignKey(Question,max_length = 100,related_name = 'answers',on_delete = models.CASCADE)
    text = models.CharField(max_length=100)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text

