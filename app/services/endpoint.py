from app.models import EndPoint
from app.utils.security import generate_secret_key,hash_auth_key

def create_endpoint(data,tenant):
    raw_signing_key = generate_secret_key()
    hashed_key = hash_auth_key(raw_signing_key)
    endpoint = EndPoint.objects.create(
        **data,
        system=tenant,
        signing_key = hashed_key
    )

    return endpoint,raw_signing_key

def get_endpoint(tenant):
    endpoints = EndPoint.objects.filter(system=tenant)
    return endpoints
