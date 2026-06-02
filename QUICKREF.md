# SENTRA Quick Reference

Fast reference guide for common tasks and endpoints.

## Getting Started

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

## API Endpoints Quick Reference

### Employees
```
GET    /employees
POST   /employees
GET    /employees/{id}
PATCH  /employees/{id}
GET    /employees/{id}/health
```

### Surveys
```
GET    /surveys
GET    /surveys/{id}
GET    /surveys/employee/{id}/recent
GET    /surveys/stats/department/{id}
```

### Alerts
```
GET    /alerts
GET    /alerts/{id}
PATCH  /alerts/{id}/resolve
GET    /alerts/at-risk/employees
```

### Webhooks
```
POST   /webhooks/typeform
POST   /webhooks/survey/process
GET    /webhooks/task/{id}
```

## Frontend Routes

```
/                  Home
/dashboard         Main dashboard
/employees         Employee list
/surveys           Recent surveys
/analytics         Analytics & trends
```

## Key Features

### ✅ Sentiment Analysis
- Real-time sentiment scoring
- 7-emotion recognition
- Trend tracking

### ✅ Risk Detection
- Burnout indicators
- Resignation risk flags
- Mental health concerns
- Workplace conflicts

### ✅ Health Scoring
- Multi-factor calculation
- 0-100 scale
- Risk level mapping

### ✅ Alert Management
- Automatic alert generation
- Manual resolution
- Department filtering

### ✅ Analytics
- Trend visualization
- Department comparisons
- Emotion breakdowns

## Environment Variables

```
POSTGRES_USER=sentra_admin
POSTGRES_PASSWORD=sentra_secure_2024
POSTGRES_DB=sentra_db

MONGO_URI=mongodb://mongo:27017/sentra_unstructured

REDIS_URL=redis://redis:6379

HF_MODEL_NAME=cardiffnlp/twitter-roberta-base-sentiment-latest
HF_EMOTION_MODEL=j-hartmann/emotion-english-distilroberta-base

TYPEFORM_API_TOKEN=your-token
TYPEFORM_WEBHOOK_SECRET=your-secret

SECRET_KEY=your-secret-key
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Port already in use | Change port in docker-compose.yml |
| Database connection error | Restart PostgreSQL: `docker-compose restart postgres` |
| Model not found | Run: `python -m spacy download en_core_web_sm` |
| CORS errors | Check `.env` NEXT_PUBLIC_API_URL |
| Webhook not working | Verify secret matches Typeform |

## Performance Tips

- Use database indexes
- Implement caching with Redis
- Batch NLP processing
- Monitor Celery queue
- Optimize frontend bundle

## Security Checklist

- [ ] Change default passwords
- [ ] Enable HTTPS
- [ ] Configure CORS
- [ ] Rotate API keys
- [ ] Enable database backups
- [ ] Set up monitoring

## Useful Commands

```bash
# View running containers
docker-compose ps

# Connect to database
docker-compose exec postgres psql -U sentra_admin -d sentra_db

# View Celery tasks
docker-compose exec celery_worker celery -A config.celery_app inspect active

# Clean up Docker
docker-compose down -v

# Run backend tests
docker-compose exec backend pytest

# View API docs
open http://localhost:8000/docs
```

## Support Resources

- API Documentation: http://localhost:8000/docs
- Architecture: See [ARCHITECTURE.md](ARCHITECTURE.md)
- Development: See [DEVELOPMENT.md](DEVELOPMENT.md)
- Deployment: See [DEPLOYMENT.md](DEPLOYMENT.md)

---

Last updated: June 2024
