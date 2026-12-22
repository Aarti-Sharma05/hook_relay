# HookRelay

A webhook delivery service. A system sends HookRelay one event, and HookRelay
makes sure every receiver service gets it: signed, retried on failure,
without duplicates, with a full log.

## How it works
1. A system signs up and receives an **auth key**.
2. The system registers its receiver endpoints. Each gets a **signing secret**.
3. The system sends an event to HookRelay using its auth key.
4. HookRelay delivers the event to every endpoint, sealed with the secret.
5. Failed deliveries are retried with increasing waits, then moved to a
   failed pile. Failed events can be replayed.
6. Every attempt is logged.

## Tech
Django, Django REST Framework, PostgreSQL, Celery, Redis, Docker

## Done means
- [ ] Events accepted via API with auth key
- [ ] Delivery to all endpoints with signature
- [ ] Retries with backoff + failed pile + replay
- [ ] Duplicate events ignored
- [ ] Per-system rate limiting
- [ ] Delivery logs viewable in Django admin
- [ ] Runs with one command (docker compose up)
- [ ] Tests + CI passing
- [ ] Deployed, with a demo in this README

## Not building
Frontend, billing, signup pages. See V2.md for later ideas.

