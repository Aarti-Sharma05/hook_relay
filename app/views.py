from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import TenantSerializer,EndpointSerializer,EndpointViewSerializer
from rest_framework import status
from app.services.tenant import create_tenant
from app.services.endpoint import create_endpoint,get_endpoint
from app.utils.authentication import TenantAPIKeyAuthentication
from rest_framework.permissions import IsAuthenticated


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

class EndPointView(APIView):

    authentication_classes=[TenantAPIKeyAuthentication]
    permission_classes=[IsAuthenticated]

    def post(self,request):
        '''Create service for a system'''
        serializer_data = EndpointSerializer(data = request.data)
        serializer_data.is_valid(raise_exception=True)
        tenant = request.user
        endpoint,raw_signing_key = create_endpoint(
            serializer_data.validated_data,
            tenant
        )
        response = EndpointSerializer(endpoint).data
        response['signing_key']=raw_signing_key

        return Response(
            data = response,
            status=status.HTTP_201_CREATED
        )

    def get(self,request):
        '''Get list of services & their endpoint of a system'''
        endpoints = get_endpoint(request.user)
        serialized_endpoint = EndpointViewSerializer(endpoints,many=True)
        return Response(
            serialized_endpoint.data,
            status=status.HTTP_200_OK
        )
