from django.urls import path
# from .views import TaskListCreateAPIView, TaskDetailAPIView
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("tasks",views.TaskViewSet,basename="task")

urlpatterns = router.urls



'''urlpatterns = [
	# CLASS BASED API VIEWS
	# path("tasks/",TaskListCreateAPIView.as_view()),
	# path("tasks/<int:pk>/",TaskDetailAPIView.as_view()),

	# FUNCTION BASED VIEWS
	# path('tasks/',views.task_list_create),
	# path('tasks/<int:pk>/',views.task_detail),

	# CLASS BASED GENERIC VIEWS
	# path('tasks/',views.TaskListCreateAPIView.as_view()),
	# path('tasks/<int:pk>/',views.TaskDetailAPIView.as_view()),

	# MIXINS + GENERIC API VIEW
	# path('tasks/',views.TaskListCreateMixinView.as_view()),
	# path('tasks/<int:pk>/',views.TaskDetailMixinView.as_view()),
]'''