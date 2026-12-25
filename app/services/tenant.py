from app.models import Tenant
from app.utils.security import generate_secret_key,hash_auth_key

def create_tenant(data):
    auth_= generate_secret_key()
    hashed_key = hash_auth_key(auth_)
    print(f"Hashed key : {hashed_key} & raw key : {auth_}")
    tenant = Tenant.objects.create(
        **data,
        auth_key=hashed_key
    )
    return tenant,auth_