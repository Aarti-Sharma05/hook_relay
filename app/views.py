from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from app.serializers import TenantSerializer
from rest_framework import status
from app.services.tenant import create_tenant


class TenantView(APIView):

    def post(self,request):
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

    def get(self,request):
        return Response(data={"message": "Health check"},status=status.HTTP_200_OK)