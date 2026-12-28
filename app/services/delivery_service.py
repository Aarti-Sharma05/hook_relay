from app.models import Event
import httpx

async def send_to_services(event_id):
    events =await Event.objects.prefetch_related("services").aget(event_id=event_id)
    services = list(events.services.all())

    async with httpx.AsyncClient() as client:
        for service in services:
                resp = await client.post(service.endpoint)
                print(resp.status_code)
        