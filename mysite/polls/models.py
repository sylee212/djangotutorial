"""
This class is where the DB is created 

for this tutorial 
@https://docs.djangoproject.com/en/5.2/intro/tutorial02/

for models
@info: https://docs.djangoproject.com/en/5.2/topics/db/models/ 
"""

from django.db import models
from django.utils import timezone
import datetime

# Create your models here.

class question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.question_text
    
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
    
    
class choice(models.Model):
    question = models.ForeignKey(question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text



