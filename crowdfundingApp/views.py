from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:# try to get user from data base
            user_obj = User.objects.get(email=email)# get user that has the same email
            # authenticate make sure the user name and email correct
            user = authenticate(request, username=user_obj.username, password=password)# get user's user name and password
            if user is not None: # the password and username correct
                login(request, user) # login , make django know that user is loged in
                return redirect('home') 
            else:
                error = "Incorrect password"
        except User.DoesNotExist: # exception the email is not exist
            error = "Email doesn't exist"
        return render(request, 'crowdfundingApp/login.html', {'error': error}) # return the page with error
    return render(request, 'crowdfundingApp/login.html')


import re # regex use for phone number validation
from .models import UserProfile

def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone = request.POST.get('phone')

        errors = [] # list for collect the errors

        if password != confirm_password: 
            errors.append("Passwords do not match.")
        
        if not re.match(r'^01[0125][0-9]{8}$', phone):
            errors.append("Invalid phone number.")
        
        # prevent dublicate the user name and email
        if User.objects.filter(username=username).exists(): 
            errors.append("Username already exists.")
        
        if User.objects.filter(email=email).exists():
            errors.append("Email already exists.")
    
        if not errors: # if no errors create new user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            UserProfile.objects.create(user=user, phone=phone) # connect the new user with new profile contains the phone number
            login(request, user)
            return redirect('home')
        return render(request, 'crowdfundingApp/register.html', {'errors': errors})
    
    return render(request, 'crowdfundingApp/register.html')


# create project ------------------------------------------------------------
from .models import Project

@login_required
def create_project(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        details = request.POST.get('details')
        total_target = request.POST.get('total_target')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        image = request.FILES.get('image')

        project = Project(
            owner=request.user,
            title=title,
            details=details,
            total_target=total_target,
            start_date=start_date,
            end_date=end_date,
            image=image
        )
        project.save()
        return redirect('home')

    return render(request, 'crowdfundingApp/create_project.html')


# show all projects in home page------------------------------
def home(request):
    projects = Project.objects.all()
    return render(request, 'crowdfundingApp/home.html', {'projects': projects})

# show my project function ---------------------------- 

@login_required
def my_projects(request):
    user_projects = Project.objects.filter(owner=request.user)# the projects with the filter condition true
    return render(request, 'crowdfundingApp/my_projects.html', {'projects': user_projects})


# edit project ---------------------------------------
@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)

    if request.method == 'POST':
        project.title = request.POST.get('title')
        project.details = request.POST.get('details')
        project.total_target = request.POST.get('total_target')
        project.start_date = request.POST.get('start_date')
        project.end_date = request.POST.get('end_date')

        if request.FILES.get('image'):
            project.image = request.FILES['image']

        project.save()
        return redirect('my_projects')

    return render(request, 'crowdfundingApp/edit_project.html', {'project': project})

# login function -----------------------------
@login_required
def delete_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, owner=request.user)
    if request.method == 'POST':
        project.delete()
        return redirect('my_projects')
    return render(request, 'crowdfundingApp/delete_project.html', {'project': project})

# logout function -----------------------------
def logout_view(request):
    logout(request)
    return redirect('login')

# project view function ------------------------
def project_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    return render(request, 'crowdfundingApp/project_details.html', {'project': project})