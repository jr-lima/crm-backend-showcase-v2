# Runbooks

## Deploy to Production

```bash
# 1. Build images
make -C src build

# 2. Deploy blue (or green)
make -C src deploy-blue

# 3. Verify health
curl https://api.seudominio.com/health
```

## Database Migration

```bash
# 1. Backup
pg_dump -h localhost -U postgres crm > backup_$(date +%Y%m%d).sql

# 2. Run migration
make -C src migrate

# 3. Verify
curl https://api.seudominio.com/health
```

## Incident: WhatsApp Disconnected

```bash
# 1. Check Evolution API
curl -H "apikey: $EVOLUTION_API_KEY" http://localhost:8080/instance/connectionState/crm-imobiliario

# 2. Restart Evolution API
docker-compose restart evolution-api
```

## Incident: High API Latency

```bash
# 1. Check Prometheus metrics
curl https://api.seudominio.com/metrics | grep http_request_duration

# 2. Check database connections
docker-compose exec postgres psql -U postgres -c "SELECT count(*) FROM pg_stat_activity;"
```
