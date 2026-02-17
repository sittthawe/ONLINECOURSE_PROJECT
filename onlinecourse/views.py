from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Course, Question, Choice, Submission


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'onlinecourse/course_list.html', {'courses': courses})


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'onlinecourse/course_detail.html', {'course': course})


@login_required
def submit_exam(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    if request.method == 'POST':
        selected_choices = request.POST.getlist('choices')

        submission = Submission.objects.create(
            user=request.user,
            course=course
        )

        submission.choices.set(selected_choices)

        return redirect('exam_result', submission_id=submission.id)


@login_required
def exam_result(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)

    total_score = 0
    total_possible = 0

    for question in submission.course.question_set.all():
        total_possible += question.grade

        correct_choices = set(question.choice_set.filter(is_correct=True))
        selected_choices = set(
            submission.choices.filter(question=question)
        )

        if correct_choices == selected_choices:
            total_score += question.grade

    passed = total_score >= total_possible * 0.5

    return render(request, 'onlinecourse/exam_result.html', {
        'score': total_score,
        'total': total_possible,
        'passed': passed
    })
