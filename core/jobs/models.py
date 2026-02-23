from django.db import models

# Create your models here.

class Catogory(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        ordering = ['name']
    def __str__(self):
        return self.name
    
class Job(models.Model):
    catogort = models.ForeignKey(Catogory, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    position_salary = models.IntegerField()
    position_location = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    company_location = models.CharField(max_length=255)
    company_email = models.EmailField(blank=True, null=True)
    company_website = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey('auth.User', on_delete=models.CASCADE)    
    
    class Meta:
        ordering = ['-created_at']