from django.urls import path
from .views import *

urlpatterns = [
    path('', phone_list, name='phone-list'),
    path('create/', phone_create, name='phone-create'),
    path('detail/<int:pk>/', phone_detail, name='phone-detail'),
    path('update/<int:pk>/', phone_update, name='phone-update'),
    path('delete/<int:pk>/', phone_delete, name='phone-delete'),
]