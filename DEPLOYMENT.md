# SENTRA - Deployment Guide

Production deployment checklist and instructions for SENTRA.

## Pre-Deployment

### 1. Environment Setup
- [ ] Copy `.env.example` to `.env.production`
- [ ] Update sensitive values (API keys, database passwords)
- [ ] Set `DEBUG=false`
- [ ] Update `SECRET_KEY` with strong random value
- [ ] Configure Typeform webhook URL

### 2. Security
- [ ] Enable HTTPS/TLS
- [ ] Configure CORS properly (not `*`)
- [ ] Set up firewall rules
- [ ] Rotate API keys
- [ ] Enable database backups

### 3. Database
- [ ] Run migrations: `alembic upgrade head`
- [ ] Verify indexes are created
- [ ] Set up backup strategy
- [ ] Configure replication if needed

## Docker Deployment

### Cloud Deployment (AWS, GCP, Azure)

```bash
# Build images for production
docker-compose -f docker-compose.prod.yml build

# Push to registry
docker tag sentra_backend:latest your-registry/sentra-backend:latest
docker push your-registry/sentra-backend:latest

# Deploy to Kubernetes/container service
kubectl apply -f k8s-deployment.yaml
```

## Performance Optimization

- Enable Redis caching layer
- Set up CDN for static assets
- Configure database connection pooling
- Enable gzip compression
- Use HuggingFace model quantization

## Monitoring

### Logging
```bash
docker-compose logs backend
docker-compose logs celery_worker
```

### Health Checks
```bash
curl http://your-domain/health
```

### Metrics
- Monitor CPU and memory usage
- Track API response times
- Monitor queue depth (Celery)
- Track error rates

## Scaling

### Horizontal Scaling
- Add multiple backend instances
- Load balance with nginx/HAProxy
- Use managed database services

### Vertical Scaling
- Increase container resource limits
- Upgrade GPU for ML models
- Increase cache size (Redis)

## Maintenance

### Regular Tasks
- Monitor disk space
- Rotate logs
- Update dependencies
- Backup data
- Review security logs

### Database Maintenance
```bash
# Vacuum databases
docker-compose exec postgres vacuumdb -U sentra_admin sentra_db

# Backup
docker-compose exec postgres pg_dump -U sentra_admin sentra_db > backup.sql
```

## Rollback Procedures

```bash
# Revert to previous Docker images
docker-compose down
git checkout previous-version
docker-compose up -d
```

## Support

For production issues:
1. Check logs: `docker-compose logs [service]`
2. Verify health endpoints
3. Review monitoring dashboards
4. Check resource usage
