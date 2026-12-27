from rest_framework import serializers
from app.models import Tenant,Service,Event

class TenantSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(error_messages = {'invalid': 'Please enter a valid format'})
    class Meta:
        model=Tenant
        fields = ['id','name','email','registered_date','auth_key']
        read_only_fields = ['id','registered_date','auth_key']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        read_only_fields = ['id','signing_key','registered_date']
        exclude=["system"]

class ServiceViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        exclude=['signing_key']

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        exclude = ["system"]