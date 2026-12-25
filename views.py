from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Course, Lesson, Question, Choice, Submission


def course_list(request):
    courses = Course.objects.all().order_by("name")
    return render(request, "onlinecourse/course_list.html", {"courses": courses})


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, "onlinecourse/course_details_bootstrap.html", {"course": course})


def mock_exam(request, lesson_id):
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    questions = lesson.questions.prefetch_related("choices").all()
    return render(request, "onlinecourse/mock_exam.html", {"lesson": lesson, "questions": questions})


def submit(request, lesson_id):
    lesson = get_object_or_404(Lesson, pk=lesson_id)
    questions = lesson.questions.prefetch_related("choices").all()
    if request.method != "POST":
        return redirect("mock_exam", lesson_id=lesson.id)

    score = 0
    results = []
    for question in questions:
        selected_id = request.POST.get(f"question_{question.id}")
        selected = question.choices.filter(pk=selected_id).first() if selected_id else None
        correct = question.choices.filter(is_correct=True).first()
        is_correct = bool(selected and selected.is_correct)
        if is_correct:
            score += 1
        results.append({
            "question": question,
            "selected": selected,
            "correct": correct,
            "is_correct": is_correct,
        })

    submission = Submission.objects.create(
        user=request.user if request.user.is_authenticated else None,
        lesson=lesson,
        score=score,
        total_questions=len(results),
    )
    request.session[f"exam_result_{submission.id}"] = [
        {
            "question": item["question"].question_text,
            "selected": item["selected"].choice_text if item["selected"] else "Not answered",
            "correct": item["correct"].choice_text if item["correct"] else "Not configured",
            "is_correct": item["is_correct"],
        } for item in results
    ]
    return redirect("show_exam_result", submission_id=submission.id)


def show_exam_result(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)
    results = request.session.get(f"exam_result_{submission.id}", [])
    return render(request, "onlinecourse/exam_result.html", {
        "submission": submission,
        "results": results,
    })
