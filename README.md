# SENTRA - Employee Health Tracking System

An AI-powered employee health and wellness tracking platform that uses sentiment analysis, emotion recognition, and NLP to monitor employee wellbeing in real-time.

## 🎯 Features

- **Real-time Sentiment Analysis**: Process employee feedback with advanced NLP
- **Emotion Recognition**: Detect 7 core emotions (joy, sadness, anger, fear, surprise, disgust, neutral)
- **Risk Flagging**: Automatic detection of burnout, resignation risk, mental health concerns
- **Department Analytics**: Aggregate metrics and trends by team
- **AI-Powered Alerts**: Intelligent alert system for at-risk employees
- **Multi-Database Architecture**: PostgreSQL for structured data, MongoDB for unstructured text
- **Async Processing**: Celery workers for heavy NLP tasks
- **Typeform Integration**: Direct webhook integration for survey responses
- **Bias Auditing**: Built-in fairness and bias detection in AI models

## 🏗️ Architecture

```
SENTRA
├── Backend (FastAPI + Python)
│   ├── PostgreSQL - Structured metrics, alerts, employees
│   ├── MongoDB - Raw survey text and NLP outputs
│   ├── Redis - Caching and task queue
│   ├── Celery - Async NLP processing
│   └── HuggingFace Models - Sentiment & Emotion
├── Frontend (Next.js + React)
│   ├── Dashboard with real-time metrics
│   ├── Employee management interface
│   ├── Survey visualization
│   └── Analytics and reporting
└── Infrastructure
    ├── Docker & Docker Compose
    └── Production-ready configurations
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.10+
- Node.js 18+

### Setup with Docker Compose

```bash
# Clone or navigate to project
cd sentra

# Create .env file from example
cp .env.example .env

# Build and start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
```

**Services will be available at:**
- Backend API: http://localhost:8000
- Frontend: http://localhost:3000
- PostgreSQL: localhost:5432
- MongoDB: localhost:27017
- Redis: localhost:6379

### Local Development Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm

# Start development server
uvicorn main:app --reload

# In another terminal, start Celery worker
celery -A config.celery_app worker --loglevel=info
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build
npm start
```

## 📚 API Documentation

Once running, access interactive API docs at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔌 Webhook Integration

### Typeform Webhooks

Set your Typeform webhook URL to:
```
http://your-domain/webhooks/typeform
```

Headers required:
```
Content-Type: application/json
Authorization: Bearer {TYPEFORM_WEBHOOK_SECRET}
```

## 🧠 AI Models

### Sentiment Analysis
- **Model**: `cardiffnlp/twitter-roberta-base-sentiment-latest`
- **Output**: Positive, Neutral, Negative scores
- **Fine-tuned on**: Twitter/X data for casual sentiment

### Emotion Recognition
- **Model**: `j-hartmann/emotion-english-distilroberta-base`
- **Emotions**: Joy, Sadness, Anger, Fear, Surprise, Disgust, Neutral
- **Use Case**: Detailed emotion breakdowns in survey responses

### NLP Processing
- **Library**: SpaCy + NLTK
- **Features**: Named Entity Recognition, Tokenization, Lemmatization
- **Custom Risk Taxonomy**: Burnout, resignation risk, mental health, workplace conflict

## 📊 Database Schema

### PostgreSQL (Structured Data)
- `employees` - Employee records with health scores
- `departments` - Organizational structure
- `survey_responses` - Processed survey metadata
- `alerts` - Alert history and resolution status
- `department_metrics` - Aggregated analytics

### MongoDB (Unstructured Data)
- `raw_survey_texts` - Full survey responses with NLP outputs
- Stores raw answers, cleaned texts, tokens, entities, AI analysis

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- Environment variable management
- CORS configuration
- API rate limiting

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📈 Performance Optimization

- Redis caching layer for frequent queries
- Async processing with Celery for heavy tasks
- Connection pooling (SQLAlchemy)
- Index optimization on database queries
- Frontend code splitting and lazy loading

## 🛠️ Development

### Adding New Features

1. **Backend Endpoint**:
   - Create schema in `schemas/`
   - Add model in `models/` if needed
   - Create router in `routers/`
   - Add service logic in `services/`

2. **Frontend Component**:
   - Create component in `src/components/`
   - Add types in `src/types/index.ts`
   - Use custom hooks from `src/hooks/`

### Code Structure

- **config/**: Database and app settings
- **models/**: SQLAlchemy ORM models
- **schemas/**: Pydantic validation schemas
- **routers/**: API endpoints organized by domain
- **services/**: Business logic and NLP processing
- **utils/**: Helper functions and utilities

## 📝 Logging

Logs are configured to output to console and files:
- Backend logs: `backend/logs/`
- Level: DEBUG in development, INFO in production

## 🤝 Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit pull request

## 📄 License

Proprietary - SENTRA Employee Health Tracking System

## 🆘 Support

For issues and questions:
- Check GitHub Issues
- Review API documentation at `/docs`
- Check logs: `docker-compose logs [service]`

## 🔄 Deployment

See `DEPLOYMENT.md` for production deployment guide.

---

**Built with ❤️ for employee wellbeing**
# SENTRA
