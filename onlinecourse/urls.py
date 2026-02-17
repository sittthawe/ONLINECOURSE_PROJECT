from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<int:pk>/', views.course_detail, name='course_detail'),
    path('submit_exam/<int:course_id>/', views.submit_exam, name='submit_exam'),
    path('exam_result/<int:submission_id>/', views.exam_result, name='exam_result'),
]
