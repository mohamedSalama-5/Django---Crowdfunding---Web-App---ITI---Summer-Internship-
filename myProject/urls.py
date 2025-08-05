"""
URL configuration for myProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from crowdfundingApp import views as crowd
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', crowd.home, name='home'),
    path('login/', crowd.login_view, name='login'),
    path('register/', crowd.register_view, name='register'),
    path('create_project/',crowd.create_project,name='create_project'),
    path('my_projects/', crowd.my_projects, name='my_projects'),
    path('edit_project/<project_id>/',crowd.edit_project, name='edit_project'),
    path('delete_project/<project_id>/',crowd.delete_project, name='delete_project'),
    path('logout/', crowd.logout_view, name='logout'),
    path('project_details/<project_id>',crowd.project_view,name='project_details'),
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
