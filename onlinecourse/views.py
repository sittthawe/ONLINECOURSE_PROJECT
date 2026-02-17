from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Course, Question, Choice, Submission


def index(request):
    courses = Course.objects.all()
    return render(request, 'onlinecourse/index.html', {'courses': courses})


from django.contrib.auth.decorators import login_required

@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    if request.method == 'POST':
        submission = Submission.objects.create(
            course=course,
            user=request.user
        )

        for key, value in request.POST.items():
            if key.startswith('choice'):
                choice_id = int(value)
                choice = Choice.objects.get(pk=choice_id)
                submission.choices.add(choice)

        return redirect('onlinecourse:show_exam_result',
                        course_id=course.id,
                        submission_id=submission.id)

    questions = Question.objects.filter(lesson__course=course)


    return render(request, 'onlinecourse/exam.html', {
        'course': course,
        'questions': questions
    })



def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)

    selected_choices = submission.choices.all()

    correct_count = 0
    total = 0

    for question in Question.objects.filter(lesson__course=course):
        total += 1
        correct_choices = question.choice_set.filter(is_correct=True)
        selected_for_question = selected_choices.filter(question=question)

        if set(correct_choices) == set(selected_for_question):
            correct_count += 1

    score = (correct_count / total) * 100 if total > 0 else 0

    return render(request, 'onlinecourse/result.html', {
        'course': course,
        'score': score,
        'correct_count': correct_count,
        'total': total
    })
