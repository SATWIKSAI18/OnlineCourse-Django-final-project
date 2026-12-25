# OnlineCourse Django Final Project

A complete Django project prepared for the Mark Skills Network final-project rubric.

## Included rubric files
- `onlinecourse/models.py`: Course, Lesson, Instructor, Enrollment, Question, Choice, Submission models.
- `onlinecourse/admin.py`: seven imported model classes, QuestionInline, ChoiceInline, QuestionAdmin, LessonAdmin.
- `onlinecourse/templates/onlinecourse/course_details_bootstrap.html`: course details and related lessons using Django template tags and Bootstrap.
- `onlinecourse/views.py`: `submit` and `show_exam_result`.
- `onlinecourse/urls.py`: routes for `submit` and `show_exam_result`.

## Run locally (Windows PowerShell)
1. Install Python 3.10+.
2. Extract the ZIP.
3. Open PowerShell in the extracted `OnlineCourse-Django-Final-Project` folder.
4. Run:
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   py manage.py migrate
   py manage.py seed_demo
   py manage.py createsuperuser
   py manage.py runserver
   ```
5. Open `http://127.0.0.1:8000/admin/` and sign in with the superuser you created.
6. Open `http://127.0.0.1:8000/` to view the course and demo exam.

## Create the two screenshots
- `03-admin-site.png`: open `/admin/` after signing in. Make sure both **Authentication and Authorization** and **OnlineCourse** are visible on the admin index page. Capture the screen and save it with this exact filename.
- `07-final.png`: open the course, start the mock exam, select the correct answers (shown in the demo data), submit, and capture the result page showing **Congratulations**, score, and exam results.

## GitHub upload
Create a **public** repository named `OnlineCourse-Django-Final-Project`. Upload the *extracted folder contents* (not just this ZIP) so that `manage.py`, `onlinecourse/`, and `onlinecourse_project/` are at the repository root. See the step-by-step instructions in ChatGPT.

This is a learning/demo implementation. Review it, run it locally, and make sure the screenshots are genuine screenshots of your running project before submitting.
