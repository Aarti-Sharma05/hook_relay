from app.models import Event,Service
from django.db import transaction

@transaction.atomic
def create_event(data,tenant):
    services = get_services(data,tenant)
    event = Event.objects.create(**data,system=tenant)
    event.services.set(services)
    return event

def get_services(data,tenant):
    services = Service.objects.filter(event_types__contains=data["event_occurred"],system=tenant)
    return services