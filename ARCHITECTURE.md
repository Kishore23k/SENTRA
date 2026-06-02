# SENTRA Architecture

High-level overview of SENTRA's architecture and components.

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     SENTRA Platform                         │
└─────────────────────────────────────────────────────────────┘
         │                         │                    │
         ▼                         ▼                    ▼
    ┌─────────────┐         ┌──────────────┐      ┌─────────┐
    │  Frontend   │         │   API        │      │ Webhooks│
    │ (Next.js)   │◄────────│ (FastAPI)    │◄─────│Typeform │
    │ React       │         │              │      │         │
    └─────────────┘         └──────────────┘      └─────────┘
                                   │
                    ┌──────────────┼──────────────┐
                    ▼              ▼              ▼
            ┌──────────────┐  ┌─────────┐  ┌──────────┐
            │ PostgreSQL   │  │ MongoDB │  │  Redis   │
            │ (Structured) │  │(Raw)    │  │ (Cache)  │
            └──────────────┘  └─────────┘  └──────────┘
                    │
                    ▼
            ┌──────────────────┐
            │  Celery Workers  │
            │ (NLP Processing) │
            └──────────────────┘
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
    ┌────────┐ ┌─────────┐ ┌──────────┐
    │ SpaCy  │ │ NLTK    │ │HuggingFace
    │(NER)   │ │(Tokenize)│ │(Sentiment)
    └────────┘ └─────────┘ └──────────┘
```

## Key Components

### Frontend (Next.js + React)
- **App Router**: Page-based navigation
- **Components**: Reusable UI components
- **Hooks**: Custom data fetching hooks
- **Styling**: Tailwind CSS + custom CSS

### Backend (FastAPI)
- **Routers**: RESTful API endpoints organized by domain
- **Services**: Business logic and AI processing
- **Models**: Database models (PostgreSQL + MongoDB)
- **Schemas**: Pydantic validation
- **Config**: Settings and database configuration

### Databases
- **PostgreSQL**: Employee data, health scores, alerts, metrics
- **MongoDB**: Raw survey text, NLP analysis results
- **Redis**: Session caching, task queue

### AI/NLP Pipeline
1. **Sentiment Analysis**: HuggingFace RoBERTa model
2. **Emotion Recognition**: Multi-emotion model
3. **NLP Processing**: SpaCy NER, NLTK tokenization
4. **Risk Detection**: Keyword-based pattern matching
5. **Health Scoring**: Multi-factor algorithm

### Task Queue (Celery)
- Async survey processing
- Heavy NLP computations
- Email notifications
- Scheduled reports

## Data Flow

### Survey Processing Flow

```
1. Typeform Webhook Received
         │
         ▼
2. Parse & Validate
         │
         ▼
3. Store Raw Data (MongoDB)
         │
         ▼
4. Queue for Processing (Celery)
         │
         ▼
5. NLP Pipeline
   ├─ Clean & Tokenize
   ├─ Sentiment Analysis
   ├─ Emotion Analysis
   ├─ Extract Keywords
   └─ Identify Risk Flags
         │
         ▼
6. Calculate Health Score
         │
         ▼
7. Store Results (PostgreSQL)
         │
         ▼
8. Generate Alerts
         │
         ▼
9. Update Employee Record
         │
         ▼
10. Notify Managers
```

## AI Model Selection

### Why These Models?

**Sentiment Analysis: cardiffnlp/twitter-roberta-base-sentiment**
- Trained on informal, conversational text
- Employee feedback is often casual
- Good performance on social media style language

**Emotion Recognition: j-hartmann/emotion-english-distilroberta-base**
- Supports 7 core emotions
- Lightweight and fast
- Well-suited for workplace scenarios

**NER: SpaCy en_core_web_sm**
- Lightweight and fast
- Good entity recognition
- Can extract department names, roles, etc.

## Scalability Considerations

### Current Limits
- Single backend instance
- PostgreSQL vertical scaling
- Celery workers on one machine

### For Production Scale

1. **Horizontal Backend Scaling**
   - Deploy multiple FastAPI instances
   - Use load balancer (nginx, HAProxy)
   - Shared Redis for sessions

2. **Database Scaling**
   - PostgreSQL: Use managed service (RDS, Cloud SQL)
   - MongoDB: Configure replication
   - Connection pooling

3. **Worker Scaling**
   - Deploy multiple Celery workers
   - Use message broker (RabbitMQ, AWS SQS)
   - Monitor queue depth

4. **Caching**
   - Redis cluster for distributed cache
   - CDN for frontend assets
   - Query result caching

## Security Architecture

### Authentication & Authorization
- JWT tokens for API
- Session management
- Role-based access control

### Data Protection
- Encrypted connections (HTTPS/TLS)
- Encrypted sensitive fields
- Database backups with encryption
- GDPR compliance

### API Security
- Rate limiting
- Input validation
- CORS configuration
- SQL injection prevention
- XSS protection

## Performance Optimizations

1. **Database**
   - Indexed queries
   - Connection pooling
   - Query optimization

2. **Caching**
   - Redis for frequent queries
   - Browser caching for static assets
   - API response caching

3. **Processing**
   - Async task processing
   - Batch operations
   - Model quantization

4. **Frontend**
   - Code splitting
   - Lazy loading
   - Image optimization

## Monitoring & Observability

### Metrics to Track
- API response times
- Database query performance
- Celery queue depth
- Cache hit rates
- Error rates

### Logging
- Structured logging
- Centralized log aggregation
- Performance profiling

### Alerting
- Service health checks
- Error rate thresholds
- Resource utilization
- Queue depth warnings

---

For more details, see individual service documentation.
