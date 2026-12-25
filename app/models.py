from django.db import models

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True,null=True)
    auth_key = models.TextField()
    registered_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['auth_key'],name="unique_auth_key_constraint"),
            models.UniqueConstraint(fields = ['email'],name='unique_email_constraint')
        ]