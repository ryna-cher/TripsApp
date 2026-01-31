from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.project_list),
    path('projects/create/', views.project_create),
    path('projects/<int:project_id>/delete/', views.project_delete),

    path('projects/<int:project_id>/places/', views.place_list),
    path('projects/<int:project_id>/places/add/', views.place_add),
    path('projects/<int:project_id>/places/<int:place_id>/update/',views.place_update),
]
