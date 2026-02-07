from rest_framework import serializers
from .models import *

class AnswerSerializer(serializer.ModelSerializer):
    class Meta:
        model = Answer
        fields = '__all__'

class QuestionSerializer(serializer.ModelSerializer):
    answers = AnswerSerializer(many=True,read_only = True)
    class Meta:
        model = Question
        fields = ['id','text','answers']

class QuizSerializer(serializer.ModelSerializer):
    questions = QuestionSerializer(many=True,read_only=True)
    class Meta:
        model = Quiz
        fields = ['id','title','questions']
    



