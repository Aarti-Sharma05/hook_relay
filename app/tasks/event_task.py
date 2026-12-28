from celery import shared_task
import asyncio
from app.services.delivery_service import send_to_services

@shared_task
def deliver_event(event_id): 
        asyncio.run(send_to_services(event_id))