# Production Deployment

## Blue/Green Deploy

```bash
# Deploy to blue environment
make -C src deploy-blue

# Deploy to green environment
make -C src deploy-green
```

## Docker Compose Files

- `docker-compose.prod.blue.yml` — Blue environment
- `docker-compose.prod.green.yml` — Green environment
- `docker-compose.staging.yml` — Staging environment

## Nginx Configuration

See `src/nginx/` for reverse proxy configs with SSL termination.

## Systemd Services

Services managed via Docker Compose, but systemd units available for host-level management.
