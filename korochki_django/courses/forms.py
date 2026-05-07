import re
from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import Profile, CourseApplication, Review


class RegisterForm(forms.Form):
    username = forms.CharField(label='Логин', max_length=30)
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    full_name = forms.CharField(label='ФИО', max_length=150)
    phone = forms.CharField(label='Телефон', max_length=16)
    email = forms.EmailField(label='Электронная почта')

    def clean_username(self):
        username = self.cleaned_data['username']
        if not re.fullmatch(r'[A-Za-z0-9]{6,}', username):
            raise forms.ValidationError('Логин: латиница и цифры, минимум 6 символов.')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Такой логин уже занят.')
        return username

    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 8:
            raise forms.ValidationError('Пароль должен быть минимум 8 символов.')
        return password

    def clean_full_name(self):
        full_name = self.cleaned_data['full_name']
        if not re.fullmatch(r'[А-Яа-яЁё\s]+', full_name):
            raise forms.ValidationError('ФИО должно содержать только кириллицу и пробелы.')
        return full_name

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not re.fullmatch(r'8\(\d{3}\)\d{3}-\d{2}-\d{2}', phone):
            raise forms.ValidationError('Телефон должен быть в формате 8(XXX)XXX-XX-XX.')
        return phone

    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password'],
            email=self.cleaned_data['email'],
        )
        Profile.objects.create(
            user=user,
            full_name=self.cleaned_data['full_name'],
            phone=self.cleaned_data['phone'],
        )
        return user


class LoginForm(forms.Form):
    username = forms.CharField(label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    def clean(self):
        cleaned = super().clean()
        username = cleaned.get('username')
        password = cleaned.get('password')
        if username and password:
            user = authenticate(username=username, password=password)
            if user is None:
                raise forms.ValidationError('Неверный логин или пароль.')
            cleaned['user'] = user
        return cleaned


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = CourseApplication
        fields = ['course_name', 'start_date', 'payment_method']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text']
