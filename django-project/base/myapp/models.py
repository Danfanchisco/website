from django.db import models



# Create your models here.
class dog(models.Model):
    name = models.CharField(max_length=100)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey('self', on_delete=models.CASCADE)

    def __str__(self):
        return self.name