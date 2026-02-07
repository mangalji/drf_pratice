from django.urls import path,include
from .api import SimpleApi

urlpatterns = [
            path('api/hello',SimpleApi.as_view()),
        ]

