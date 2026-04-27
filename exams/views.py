from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ExamForm

@login_required
def dashboard(request):
    return render(request, 'exams/dashboard.html')

@login_required
def fill_exam_form(request):
    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success_page')
    else:
        form = ExamForm()
    return render(request, 'exams/exam_form.html', {'form': form})

@login_required
def success_page(request):
    return render(request, 'exams/success.html')
