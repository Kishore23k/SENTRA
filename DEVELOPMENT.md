# Development Guide

Quick start guide for developers working on SENTRA.

## Prerequisites

- Python 3.10+
- Node.js 18+
- Docker & Docker Compose
- Git

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Clone repository
cd sentra

# Run initialization script
chmod +x init.sh
./init.sh

# Access services
# Backend: http://localhost:8000
# Frontend: http://localhost:3000
# Docs: http://localhost:8000/docs
```

### Local Development (No Docker)

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm

# Run development server
uvicorn main:app --reload

# In another terminal, run Celery worker
celery -A config.celery_app worker --loglevel=info
```

#### Frontend Setup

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

## Project Structure

```
sentra/
├── backend/          # FastAPI application
│   ├── config/       # Configuration files
│   ├── models/       # Database models
│   ├── routers/      # API endpoints
│   ├── services/     # Business logic
│   ├── schemas/      # Request/response schemas
│   ├── utils/        # Utilities
│   └── main.py       # Application entry point
├── frontend/         # Next.js application
│   ├── src/
│   │   ├── app/      # Pages (Next.js app router)
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── types/
│   └── public/
└── docker-compose.yml
```

## Common Commands

### Backend

```bash
# Run tests
pytest

# Run linting
black .
flake8 .

# Create database migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

### Frontend

```bash
# Run tests
npm test

# Type checking
npm run type-check

# Linting
npm run lint

# Build
npm run build
```

## API Documentation

- Interactive API docs: http://localhost:8000/docs
- Alternative format: http://localhost:8000/redoc

## Database

### PostgreSQL

```bash
# Connect to PostgreSQL
docker-compose exec postgres psql -U sentra_admin -d sentra_db

# Backup database
docker-compose exec postgres pg_dump -U sentra_admin sentra_db > backup.sql

# Restore database
docker-compose exec postgres psql -U sentra_admin sentra_db < backup.sql
```

### MongoDB

```bash
# Connect to MongoDB
docker-compose exec mongo mongosh

# View surveys collection
db.raw_surveys.find()
```

### Redis

```bash
# Connect to Redis
docker-compose exec redis redis-cli

# Check memory
INFO memory

# Flush cache (careful!)
FLUSHDB
```

## Debugging

### Backend Logs
```bash
docker-compose logs -f backend
docker-compose logs -f celery_worker
```

### Frontend Logs
```bash
docker-compose logs -f frontend
```

### Debug Mode

Set `DEBUG=true` in `.env` to enable:
- Detailed error messages
- SQL logging
- Request/response logging

## Testing Workflow

1. Write test
2. Run test: `pytest path/to/test.py`
3. Implement feature
4. Run all tests: `pytest`
5. Submit PR

## Code Style

### Python
- Use Black for formatting: `black .`
- Follow PEP 8 with flake8
- Type hints required

### TypeScript/React
- Use Prettier for formatting: `npm run format`
- Follow ESLint rules
- Component naming: PascalCase
- File naming: kebab-case or PascalCase

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature

# Make changes and commit
git add .
git commit -m "feat: description"

# Push and create PR
git push origin feature/your-feature
```

## Performance Tips

- Use Redis caching for frequent queries
- Batch database operations
- Implement pagination for large datasets
- Use connection pooling
- Monitor Celery queue depth

## Troubleshooting

### Backend Issues

**ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**Database connection errors**
```bash
docker-compose restart postgres
docker-compose exec backend alembic upgrade head
```

**NLP model not found**
```bash
python -m spacy download en_core_web_sm
```

### Frontend Issues

**Dependencies conflict**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Port already in use**
```bash
# Kill process on port 3000
lsof -ti :3000 | xargs kill -9
```

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Celery Documentation](https://docs.celeryproject.io/)
- [HuggingFace Transformers](https://huggingface.co/docs/transformers)

---

Happy coding! 🚀
