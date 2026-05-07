from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RegisterForm, LoginForm, ApplicationForm, ReviewForm
from .models import CourseApplication, Review


def index(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('manager')
        return redirect('my_applications')
    return redirect('login')


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Пользователь создан.')
        return redirect('my_applications')
    return render(request, 'courses/register.html', {'form': form})


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.cleaned_data['user']
        login(request, user)
        if user.is_staff:
            return redirect('manager')
        return redirect('my_applications')
    return render(request, 'courses/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def my_applications(request):
    applications = CourseApplication.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'courses/my_applications.html', {'applications': applications})


@login_required
def create_application(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        application = form.save(commit=False)
        application.user = request.user
        application.save()
        messages.success(request, 'Заявка отправлена на рассмотрение.')
        return redirect('my_applications')
    return render(request, 'courses/application_form.html', {'form': form})


@login_required
def create_review(request, pk):
    application = get_object_or_404(CourseApplication, pk=pk, user=request.user)
    if application.status != CourseApplication.STATUS_DONE:
        messages.error(request, 'Отзыв можно оставить только после завершения обучения.')
        return redirect('my_applications')
    if hasattr(application, 'review'):
        messages.error(request, 'Отзыв по этой заявке уже оставлен.')
        return redirect('my_applications')

    form = ReviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        review = form.save(commit=False)
        review.application = application
        review.save()
        messages.success(request, 'Отзыв сохранен.')
        return redirect('my_applications')
    return render(request, 'courses/review_form.html', {'form': form, 'application': application})


def is_staff_user(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_staff_user, login_url='login')
def manager_view(request):
    applications = CourseApplication.objects.select_related('user', 'user__profile').order_by('-created_at')
    statuses = CourseApplication.STATUS_CHOICES
    return render(request, 'courses/manager.html', {'applications': applications, 'statuses': statuses})


@user_passes_test(is_staff_user, login_url='login')
def change_status(request, pk):
    application = get_object_or_404(CourseApplication, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        valid_statuses = [item[0] for item in CourseApplication.STATUS_CHOICES]
        if status in valid_statuses:
            application.status = status
            application.save()
            messages.success(request, 'Статус обновлен.')
    return redirect('manager')
