from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Quote(models.Model):
    text = models.TextField(max_length=200)
    author = models.CharField(max_length=150)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.author}: {self.text}"
    
class UserRandomQuote(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    quote = models.ForeignKey(Quote, on_delete=models.CASCADE)
    date = models.DateField()


    def __str__(self):
        return f"{self.user.username} - {self.date}"
    