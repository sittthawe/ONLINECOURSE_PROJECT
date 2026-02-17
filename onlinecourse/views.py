from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Course, Question, Choice, Submission


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'onlinecourse/course_list.html', {
        'course_list': courses
    })


def course_detail(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    questions = Question.objects.filter(course=course)

    return render(request,
                  'onlinecourse/course_details_bootstrap.html',
                  {
                      'course': course,
                      'questions': questions
                  })


@login_required
def submit(request, course_id):
    if request.method == 'POST':

        course = get_object_or_404(Course, pk=course_id)
        questions = Question.objects.filter(course=course)

        submission = Submission.objects.create(
            user=request.user,
            course=course
        )

        selected_choices = request.POST.getlist('choice')

        total_score = 0

        for question in questions:

            correct_choices = question.choice_set.filter(is_correct=True)
            selected_for_question = Choice.objects.filter(
                id__in=selected_choices,
                question=question
            )

            if set(correct_choices) == set(selected_for_question):
                total_score += question.grade

            submission.choices.add(*selected_for_question)

        submission.score = total_score
        submission.save()

        return redirect('onlinecourse:show_exam_result',
                        course_id=course.id,
                        submission_id=submission.id)

    return redirect('onlinecourse:course_list')


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)

    questions = Question.objects.filter(course=course)
    total_grade = sum(question.grade for question in questions)

    passed = submission.score >= total_grade * 0.6

    return render(request,
                  'onlinecourse/exam_result.html',
                  {
                      'course': course,
                      'submission': submission,
                      'passed': passed,
                      'total_grade': total_grade
                  })
