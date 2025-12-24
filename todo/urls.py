from django.urls import path
from .views import task_list, add_task, toggle_complete, delete_task

urlpatterns = [
    path('', task_list, name='task_list'),
    path('add/', add_task, name='add_task'),
    path('toggle/<int:task_id>/', toggle_complete, name='toggle_complete'),
    path('delete/<int:task_id>/', delete_task, name='delete_task'),
]


