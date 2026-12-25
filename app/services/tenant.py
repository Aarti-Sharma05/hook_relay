from app.models import Tenant
from app.utils.security import generate_secret_key,hash_auth_key

def create_tenant(data):
    auth_key = generate_secret_key()
    hashed_key = hash_auth_key(auth_key)
    tenant = Tenant.objects.create(
        **data,
        auth_key=auth_key
    )
    return tenant,hashed_key