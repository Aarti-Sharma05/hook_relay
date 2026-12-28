from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import TenantSerializer,ServiceSerializer,ServiceViewSerializer,EventSerializer
from rest_framework import status
from app.services.tenant import create_tenant
from app.services.endpoint import create_Service,get_Services,get_Service,update_Service,delete_Service
from app.utils.authentication import TenantAPIKeyAuthentication
from rest_framework.permissions import IsAuthenticated
from app.services.events import create_event
from app.tasks.event_task import deliver_event

class TestView(APIView):
    '''Test view .........'''

    def post(self,request):
        '''Test endpoint'''
        print(request.body)
        print("_______________________________")
        return Response(
            {"message":"Successfully test service triggered"}
            ,status=status.HTTP_200_OK
        )

class TenantView(APIView):

    def post(self,request):
        '''Sign up for system '''
        serialized_data=TenantSerializer(data = request.data)
        serialized_data.is_valid(raise_exception=True)
        tenant,raw_key= create_tenant(
            serialized_data.validated_data
        )
        response_data = TenantSerializer(tenant).data
        response_data['auth_key']=raw_key

        return Response(
            data=response_data,
            status=status.HTTP_201_CREATED
        )

class ServiceView(APIView):
    authentication_classes=[TenantAPIKeyAuthentication]
    permission_classes=[IsAuthenticated]

    def post(self,request):
        '''Create service for a system'''
        serializer_data = ServiceSerializer(data = request.data)
        serializer_data.is_valid(raise_exception=True)
        tenant = request.user
        Service,raw_signing_key = create_Service(
            serializer_data.validated_data,
            tenant
        )
        response = ServiceSerializer(Service).data
        response['signing_key']=raw_signing_key

        return Response(
            data = response,
            status=status.HTTP_201_CREATED
        )

    def get(self,request):
        '''Get list of services & their Service of a system'''
        Services = get_Services(request.user)
        serialized_Service = ServiceViewSerializer(Services,many=True)
        return Response(
            serialized_Service.data,
            status=status.HTTP_200_OK
        )

    def patch(self,request,id):
        '''Update the service'''
        serialized_data = ServiceSerializer(request.data)
        serialized_data.is_valid()
        Service = get_Service(request.user,id)

        if not Service:
            raise Exception("Invalid service key",status=status.HTTP_400_BAD_REQUEST)

        data = update_Service(request.user,serialized_data.validated_data)
        response = ServiceViewSerializer(data).data
        return Response(
            response,
            status=status.HTTP_200_OK
        )

    def delete(self,request,id):
        Service = get_Service(request.user,id)
        if not Service:
            raise Exception("Invalid service key",status=status.HTTP_400_BAD_REQUEST)

        data = delete_Service(request.user,id)

        return Response(
            {"message" : "Service deleted"},
            status = status.HTTP_200_OK
        )


class EventView(APIView):
    authentication_classes=[TenantAPIKeyAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):
        serialized_data = EventSerializer(data=request.data)
        serialized_data.is_valid(raise_exception=True)
        data = create_event(serialized_data.validated_data,request.user)
        response = EventSerializer(data).data
        deliver_event.delay(response["event_id"])
        return Response(
            data=response,
            status=status.HTTP_201_CREATED
        )