from django.urls import path
from app.views import TenantView

urlpatterns=[
    path('sign-up',TenantView.as_view(),name='tenant-signup')
]