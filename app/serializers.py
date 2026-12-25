from rest_framework import serializers
from app.models import Tenant,EndPoint

class TenantSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(error_messages = {'invalid': 'Please enter a valid format'})
    class Meta:
        model=Tenant
        fields = ['id','name','email','registered_date','auth_key']
        read_only_fields = ['id','registered_date','auth_key']


class EndpointSerializer(serializers.ModelSerializer):
    class Meta:
        model = EndPoint
        read_only_fields = ['id','signing_key','registered_date']
        exclude=["system"]

class EndpointViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = EndPoint
        exclude=['signing_key']