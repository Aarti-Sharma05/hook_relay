from django.db import models
from django.db.models import Q

class Tenant(models.Model):
    '''Model representing system '''
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True,null=True)
    auth_key = models.TextField()
    registered_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['auth_key'],name="unique_auth_key_constraint"),
            models.UniqueConstraint(fields = ['email'],name='unique_email_constraint')
        ]
        
    @property
    def is_authenticated(self):
        return True

class EndPoint(models.Model):
    '''Model representing services & their endpoint'''
    service_name = models.CharField(max_length=255)
    endpoint = models.URLField(max_length=2048)
    event_types = models.JSONField(default=list)
    system = models.ForeignKey(Tenant,on_delete=models.CASCADE)
    signing_key = models.TextField()
    is_active= models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)