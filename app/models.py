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

class Service(models.Model):
    '''Model representing services & their Service'''
    service_name = models.CharField(max_length=255)
    endpoint = models.URLField(max_length=2048)
    event_types = models.JSONField(default=list)
    system = models.ForeignKey(Tenant,on_delete=models.CASCADE)
    signing_key = models.TextField()
    is_active= models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Event(models.Model):
    '''Model representing events '''

    event_id = models.BigAutoField(primary_key=True)
    event_occurred = models.CharField(max_length=255)
    payload = models.JSONField(default=dict)

    system = models.ForeignKey(Tenant,on_delete=models.CASCADE)
    services = models.ManyToManyField(Service,related_name="events",blank=True)

    created_on = models.DateTimeField(auto_now_add=True)

class DeliveryAttempt(models.Model):

    class DeliveryStatus(models.TextChoices):
        PENDING = 'pending', 'Pending'
        PROCESSING = 'processing', 'Processing'
        SUCCESS = 'success', 'Success'
        FAILED = 'failed', 'Failed'

    event = models.ForeignKey(Event,on_delete=models.CASCADE)
    service_id = models.IntegerField(null=False)

    delivery_attempt = models.CharField(choices=DeliveryStatus.choices,default=DeliveryStatus.PENDING)
    max_retries = models.IntegerField(default = 0)

    created_on = models.DateTimeField(auto_now_add=True)
    last_attempt = models.DateTimeField(auto_now=True)

    delivered_at = models.DateTimeField()
    response_status_code = models.IntegerField()