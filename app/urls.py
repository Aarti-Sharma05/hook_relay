from django.urls import path
from app.views import TenantView,ServiceView,EventView

urlpatterns=[
    path('sign-up',TenantView.as_view(),name='tenant-signup'),
    path('service',ServiceView.as_view(),name='service'),
    path('service/<int:id>',ServiceView.as_view(),name='service'),
    path('events/',EventView.as_view(),name='events')
]