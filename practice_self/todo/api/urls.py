from django.urls import path,include
from rest_framework.routers import DefaultRouter

# from .views import ListTodo, DetailTodo
from .views import TodoViewSet

# urlpatterns = [
#     path("",ListTodo.as_view()),
#     path("<int:pk>/",DetailTodo.as_view()),
# ]

# now we use viewsets in views so we have need to use routers 
router = DefaultRouter()
router.register("",TodoViewSet,basename='todo')
urlpatterns = router.urls

