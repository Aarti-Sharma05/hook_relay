from rest_framework import serializers
from app.models import Tenant

class TenantSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(error_messages = {'invalid': 'Please enter a valid format'})
    class Meta:
        model=Tenant
        fields = ['id','name','email','registered_date','auth_key']
        read_only_fields = ['id','registered_date','auth_key']
