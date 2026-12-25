from django.urls import path
from app.views import TenantView,EndPointView

urlpatterns=[
    path('sign-up',TenantView.as_view(),name='tenant-signup'),
    path('service',EndPointView.as_view(),name='service')
]