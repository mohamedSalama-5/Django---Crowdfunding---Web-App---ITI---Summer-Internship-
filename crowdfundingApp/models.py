
from django.db import models
from django.contrib.auth.models import User  # django class contain [username ,fname,lname,email,password,isstaff,isactiv,datejoin]

# Create your models here.

class Project(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects') # foreingKey from USER - if the user was deleted delete the project
    title = models.CharField(max_length=255)
    details = models.TextField()
    total_target = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.title
    


class UserProfile(models.Model): # add some data in the USER
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    phone = models.CharField(max_length=11)

    def __str__(self):
        return self.user.username


