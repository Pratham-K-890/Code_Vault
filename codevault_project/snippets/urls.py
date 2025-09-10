from django.urls import path
from . import views

urlpatterns = [
    path('snippet', views.snippet_list, name='snippet_list'),
    path('snippet/<int:pk>/', views.snippet_detail, name='snippet_detail'),
    path('snippet/create/', views.snippet_create, name='snippet_create'),  # create page
    path('snippet/<int:pk>/edit/', views.snippet_edit, name='snippet_edit'),
    path('snippet/<int:pk>/delete/', views.snippet_delete, name='snippet_delete'),
]
