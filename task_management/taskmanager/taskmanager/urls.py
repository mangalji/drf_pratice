"""
URL configuration for taskmanager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    )


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/',include('tasks.urls')),
    # path('api-auth/',include('rest_framework.urls')),
    path('api/token/',TokenObtainPairView.as_view(),name='token_obtain_pair'),
    path('api/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
]
# "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc2ODk5NjU3MSwiaWF0IjoxNzY4OTEwMTcxLCJqdGkiOiI0MmRhNThjM2JlM2M0MTAzODI0Zjk3NWUwN2M3NWNjMSIsInVzZXJfaWQiOiIxIn0.bxZWtmy8tAYGV-XdXIx7XTd5v7pm5hbnskRzmGJqvE8",
#     "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzY4OTEwNDcxLCJpYXQiOjE3Njg5MTAxNzEsImp0aSI6ImU5OGI2YzM3M2FmYjQ5MGY5NGVlZjM1NGMyMGI3MjY0IiwidXNlcl9pZCI6IjEifQ.qMNScL6AQyvN47t-3V2DB62KAGiQJDXcaX_SXadv0Bw"

# "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzY4OTEwNjEzLCJpYXQiOjE3Njg5MTAzMTMsImp0aSI6ImI4MzYyODJhM2Q1NDRjMTBhY2ZhN2E5ZTA5NTQ0YTNjIiwidXNlcl9pZCI6IjEifQ.KjwztTVv-a1s84tvd4kih73XWfO5bEeuzyU39BFHNKM"