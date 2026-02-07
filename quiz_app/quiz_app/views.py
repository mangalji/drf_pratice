from django.shortcuts import render
from rest_framework import viewsets, status
from .serializers import *
from .models import *
from rest_framework.response import Response
from rest_framework.decorators import action


class QuizSerializer(viewsets.ModelViewSet):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    
    @action(detail=True,method=['post'])
    def submit_answer(request,pk=None):
        question_id = request.data.get('question_id')
        answer_id = request.data.get('answer_id')

        try:
            question = Question.objects.get(id=question_id,quiz_id=pk)
        except Question.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        try:

            answer = question.answers.get(id=answer_id)
        except Answer.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        if answer.is_correct():
            return Response({'message':'correct answer'},status=status.HTTP_200_OK)
        else:
            return Response({'message':'incorrect answer'},status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True,method=['POST'])
    def add_question(self,request,pk=None):
        quiz = self.get_object()
        question_text = request.data.get('text')
        answers_data = request.data.get('answer',[])

        if question_text:
            return Response({'error':'Question text is required'},status=status.HTTP_400_BAD_REQUEST)

        question = Question.objects.create(quiz=quiz,text=question.text)
        for answer_data in answers_data:
            Answer.objects.create(
                    question=question,
                    text=answer_data['text'],
                    is_correct = answer_data['is_correct']
                    )
        return Response({'message':'question added successfully'},status=status.HTTP_201_OK_CREATED)
