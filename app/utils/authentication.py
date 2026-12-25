from rest_framework.authentication import BaseAuthentication
from app.utils.security import hash_auth_key
from app.models import Tenant
from rest_framework.exceptions import AuthenticationFailed


class TenantAPIKeyAuthentication(BaseAuthentication):

    def authenticate(self, request):

        auth_header = request.headers.get("Authorization")
        if not auth_header:
            raise AuthenticationFailed("Missing header")
        scheme,raw_key = auth_header.split(" ",1)
        print(f"RAW KEY : {raw_key}")
        hashed_key = hash_auth_key(raw_key)
        print(f"HASHED key : {hashed_key}")
        tenant = Tenant.objects.filter(auth_key=hashed_key).first()
        if not tenant:
            raise AuthenticationFailed("Invalid Authorization key")
        
        return (tenant,None)
