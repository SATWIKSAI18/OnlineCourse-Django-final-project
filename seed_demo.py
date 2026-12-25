from django.core.management.base import BaseCommand
from onlinecourse.models import Instructor, Course, Lesson, Question, Choice


class Command(BaseCommand):
    help = "Create a sample course, lesson, and mock exam for demonstration."

    def handle(self, *args, **options):
        instructor, _ = Instructor.objects.get_or_create(
            full_name="Alex Morgan", defaults={"email": "alex@example.com"}
        )
        course, _ = Course.objects.get_or_create(
            name="Introduction to Python",
            defaults={"description": "Learn Python fundamentals and test your knowledge.", "instructor": instructor},
        )
        lesson, _ = Lesson.objects.get_or_create(
            course=course, title="Python Basics",
            defaults={"content": "Variables, data types, and basic programming concepts.", "order": 1},
        )
        sample_questions = [
            ("Which keyword is used to define a function in Python?", [("func", False), ("def", True), ("function", False)]),
            ("Which data type stores a sequence of items?", [("list", True), ("integer", False), ("boolean", False)]),
            ("What is the output type of 5 > 2?", [("String", False), ("Boolean", True), ("List", False)]),
        ]
        for question_text, choices in sample_questions:
            question, _ = Question.objects.get_or_create(lesson=lesson, question_text=question_text)
            for choice_text, is_correct in choices:
                Choice.objects.get_or_create(question=question, choice_text=choice_text, defaults={"is_correct": is_correct})
        self.stdout.write(self.style.SUCCESS("Demo course and 3-question mock exam are ready."))
