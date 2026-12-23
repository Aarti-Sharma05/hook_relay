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

Week 1: Foundation

Project setup: Django, DRF, PostgreSQL, settings, .env
Model: System (the signed-up customer) with a generated auth key
Model: Endpoint (receiver address, linked to a System, with a generated signing secret)
Auth key check: reject requests without a valid key
POST /events endpoint: validate, save the event, return "got it"
Model: Event and DeliveryAttempt, and register everything in Django admin
First tests: auth works, a bad key is rejected, an event is saved

Week 2: Delivery
8. Set up Celery and Redis, and queue a task when an event arrives
9. Task: send the event to one endpoint (plain delivery first)
10. Deliver to all endpoints of that system
11. Add the signature (the "seal") to each delivery
12. Log every attempt: status, response, time
13. Retries with increasing waits when delivery fails
14. Tests with a fake receiver that fails, then succeeds

Week 3: Reliability
15. Duplicate protection (same event sent twice is delivered once)
16. Per-system rate limiting
17. Move failed events to a failed state after the final retry
18. Replay endpoint to re-send failed events
19. Cache endpoint lookups in Redis, with invalidation when endpoints change

Week 4: Ship it
20. Docker Compose, GitHub Actions CI, Swagger docs, deploy on EC2, and final README with a demo GIF

Day 24 is your feature freeze. After that, only tests, docs, and deploy.