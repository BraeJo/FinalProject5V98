from django.shortcuts import render, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import redirect
from django.contrib import messages
from .models import Project, Skill, Experience


def home(request):
    featured_projects = Project.objects.all()[:3]
    return render(request, 'portfolio/home.html', {
        'featured_projects': featured_projects,
    })


def about(request):
    experiences = Experience.objects.all()
    return render(request, 'portfolio/about.html', {
        'experiences': experiences,
    })


def projects(request):
    all_projects = Project.objects.all()
    categories = Project.CATEGORY_CHOICES
    selected = request.GET.get('category', '')
    if selected:
        all_projects = all_projects.filter(category=selected)
    return render(request, 'portfolio/projects.html', {
        'projects': all_projects,
        'categories': categories,
        'selected_category': selected,
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portfolio/project_detail.html', {
        'project': project,
    })


def skills(request):
    all_skills = Skill.objects.all()
    categories = {}
    for skill in all_skills:
        categories.setdefault(skill.category, []).append(skill)
    return render(request, 'portfolio/skills.html', {
        'skill_categories': categories,
    })


def resume(request):
    experiences = Experience.objects.all()
    all_skills = Skill.objects.all()
    return render(request, 'portfolio/resume.html', {
        'experiences': experiences,
        'skills': all_skills,
    })


def contact(request):
    submitted = False
    if request.method == 'POST':
        submitted = True
        messages.success(request, 'Thank you for your message! I will get back to you soon.')
    return render(request, 'portfolio/contact.html', {
        'submitted': submitted,
    })


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'portfolio/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'portfolio/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')
