from django.urls import path
from . import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("course/<int:course_id>/", views.course_details, name="course_details"),
    path("lesson/<int:lesson_id>/exam/", views.mock_exam, name="mock_exam"),
    path("lesson/<int:lesson_id>/submit/", views.submit, name="submit"),
    path("exam/result/<int:submission_id>/", views.show_exam_result, name="show_exam_result"),
]
