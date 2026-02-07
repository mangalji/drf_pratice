from django.urls import path
from .views import apiOverview, add_items, view_items, update_items, delete_items

urlpatterns = [
        path('',apiOverview,name='home'),
        path('create/',add_items,name='add-items'),
        path('all/',view_items,name='view-items'),
        path('update/<int:pk>/',update_items,name='update-items'),
        path('item/<int:pk>/delete',delete_items,name='delete-items'),
        ]
