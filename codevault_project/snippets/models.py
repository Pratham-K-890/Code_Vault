from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Tag(models.Model):
  name=models.CharField(max_length=50,unique=True)
  
  def __str__(self):
    return self.name

class Snippet(models.Model):
  title=models.CharField(max_length=200)  
  code=models.TextField()
  language=models.CharField(max_length=50)
  created_at=models.DateTimeField(auto_now_add=True)
  updated_at=models.DateTimeField(auto_now=True)
  owner=models.ForeignKey(User,on_delete=models.CASCADE)
  tags=models.ManyToManyField(Tag,blank=True)
  attachment = models.FileField(upload_to='attachments/', blank=True, null=True)

  def __str__(self):
    return self.title