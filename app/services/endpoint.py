from app.models import Service
from app.utils.security import generate_secret_key,hash_auth_key

def create_Service(data,tenant):
    raw_signing_key = generate_secret_key()
    hashed_key = hash_auth_key(raw_signing_key)
    service = Service.objects.create(
        **data,
        system=tenant,
        signing_key = hashed_key
    )

    return service,raw_signing_key

def get_Services(tenant):
    Services = Service.objects.filter(system=tenant)
    return Services

def update_Service(tenant,data,service_id):
    updated_Service = Service.objects.filter(system=tenant,id=service_id).update(
        **data
    )
    return updated_Service

def get_Service(tenant,id):
    service = Service.objects.filter(system=tenant,id=id).first()
    return service

def delete_Service(tenant,id):
    data = Service.objects.filter(system=tenant,id=id).delete()
    return data