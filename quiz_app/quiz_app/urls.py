from django.urls import path, include
from .views import QuizViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'quizzes',QuiZViewSet)


urlpatterns = [
        path('',router.urls),
        path('quizzes/<int:pk>/add-question/',QuizViewSet.as_view({'post':'add_question'}),name='add_question'),
        ]
