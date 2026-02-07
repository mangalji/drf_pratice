# CBV based views

'''from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated


class TaskListCreateAPIView(APIView):

	permission_classes = [IsAuthenticated]

	def get(self,request):
		# tasks = Task.objects.all()
		tasks = Task.objects.filter(user=request.user)
		serializer = TaskSerializer(tasks,many=True)
		return Response(serializer.data)

	def post(self,request):
		serializer = TaskSerializer(data=request.data)
		if serializer.is_valid():
			# serializer.save()
			serializer.save(user=request.user)
			return Response(serializer.data,status=status.HTTP_201_CREATED)
		return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class TaskDetailAPIView(APIView):
	permission_classes = [IsAuthenticated]

	def get_object(self,pk,user):
		task = get_object_or_404(Task,pk=pk)
		if task.user != user:
			return None
		return task

	def get(self,request,pk):
		task = self.get_object(pk,request.user)
		if not task:
			return Response({"detail":"you are not allowed to view this task"},status=status.HTTP_403_FORBIDDEN)

		serializer = TaskSerializer(task)
		return Response(serializer.data)

	def put(self,request,pk):
		task=self.get_object(pk,request.user)
		if not task:
			return Response({
				"detail":"you are not allowed to update this task"
				},status=status.HTTP_403_FORBIDDEN)
		serializer = TaskSerializer(task,data=request.data)
		if serializer.is_valid():
			serializer.save(user=request.user)
			return Response(serializer.data)

		return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

	def patch(self, request, pk):
		task = self.get_object(pk, request.user)
		if not task:
		    return Response(
		        {"detail": "You are not allowed to update this task"},
		        status=status.HTTP_403_FORBIDDEN
		    )
		serializer = TaskSerializer(task, data=request.data, partial=True)
		if serializer.is_valid():
		    serializer.save(user=request.user)
		    return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	def delete(self,request,pk):
		task = self.get_object(pk,request.user)
		if not task:
			return Response({"detail":"you are not allowed to delete this task."},status=status.HTTP_403_FORBIDDEN)

		task.delete()
		return Response(status=status.HTTP_204_NO_CONTENT)
'''

# FUNCTION BASED VIEWS
'''from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer

# list and create
@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def task_list_create(request):
	if request.method == 'GET':
		tasks = Task.objects.filter(user=request.user)
		serializer = TaskSerializer(tasks, many=True)
		return Response(serializer.data)

	elif request.method == 'POST':
		serializer = TaskSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save(user=request.user)
			return Response(serializer.data,status=status.HTTP_201_CREATED)
		return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# retrive, update delete 

@api_view(['GET','POST','PUT','PATCH','DELETE'])
@permission_classes([IsAuthenticated])
def task_detail(request,pk):
	try:
		task = Task.objects.get(pk=pk,user=request.user)
	except Task.DoesNotExist:
		return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)

	if request.method == 'GET':
		serializer = TaskSerializer(task)
		return Response(serializer.data)

	elif request.method in ['PUT','PATCH']:
		serializer = TaskSerializer(task,data=request.data,partial=(request.method=="PATCH"))
		if serializer.is_valid():
			serializer.save(user=request.user)
			return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	elif request.method == 'DELETE':
		task.delete()
		return Response(status=status.HTTP_204_NO_CONTENT)
'''

# CLASS BASED GENERIC VIEWS

'''from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer

class TaskListCreateView(generics.ListCreateAPIView):
	serializer_class = TaskSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user)

	def perform_create(self,serializer):
		serializer.save(user=self.request.user)

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
	serializer_class = TaskSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user)'''



# MIXINS + GENERIC API VIEW

'''from rest_framework import mixins, generics
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer

class TaskListCreateMixinView(mixins.ListModelMixin,
								mixins.CreateModelMixin,
								generics.GenericAPIView):
	serializer_class = TaskSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user)

	def get(self,request,*args,**kwargs):
		return self.list(request,*args,**kwargs)

	def post(self,request,*args,**kwargs):
		return self.create(request,*args,**kwargs)

class TaskDetailMixinView(mixins.RetrieveModelMixin,
	mixins.UpdateModelMixin,
	mixins.DestroyModelMixin,
	generics.GenericAPIView):
	
	serializer_class = TaskSerializer
	permission_classes = [IsAuthenticated]

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user)

	def get(self,request,*args,**kwargs):
		return self.retrieve(request,*args,**kwargs)

	def put(self,request,*args,**kwargs):
		return self.update(request,*args,**kwargs)

	def patch(self,request,*args,**kwargs):
		return self.partial_update(request,*args,**kwargs)

	def delete(self,request,*args,**kwargs):
		return self.destroy(request,*args,**kwargs)'''

# VIEWS USING VIEWSETS

from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer
from rest_framework.viewsets import ModelViewSet
from .permissions import IsOwner

class TaskViewSet(ModelViewSet):
	serializer_class = TaskSerializer
	permission_classes = [IsAuthenticated,IsOwner]
	filterset_fields = ['status']

	def get_queryset(self):
		return Task.objects.filter(user=self.request.user)

	def perform_create(self,serializer):
		serializer.save(user=self.request.user)