# SENTRA Project File Structure

Complete file tree of the SENTRA project:

```
sentra/
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── docker-compose.yml           # Production Docker setup
├── docker-compose.dev.yml       # Development-only services
├── init.sh                       # Quick initialization script
├── healthcheck.sh               # Service health check script
│
├── README.md                    # Main project documentation
├── PROJECT_SUMMARY.md           # This project summary
├── QUICKREF.md                  # Quick reference guide
├── ARCHITECTURE.md              # System architecture documentation
├── DEVELOPMENT.md               # Developer setup guide
├── DEPLOYMENT.md                # Production deployment guide
├── CONTRIBUTING.md              # Contribution guidelines
│
├── backend/                     # FastAPI Backend
│   ├── main.py                  # Application entry point
│   ├── requirements.txt          # Python dependencies
│   ├── Dockerfile               # Docker container setup
│   ├── API.md                   # API documentation
│   ├── init.sql                 # PostgreSQL initialization
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py          # Application settings
│   │   ├── database.py          # Database connections (PostgreSQL, MongoDB, Redis)
│   │   └── celery_config.py     # Celery async configuration
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── postgres_models.py   # SQLAlchemy ORM models
│   │   │   ├── Department
│   │   │   ├── Employee
│   │   │   ├── SurveyResponse
│   │   │   ├── Alert
│   │   │   └── DepartmentMetrics
│   │   └── mongo_models.py      # MongoDB schemas
│   │       └── RawSurveyText
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── survey.py            # Survey validation schemas
│   │   ├── sentiment.py         # Sentiment/emotion schemas
│   │   └── employee.py          # Employee schemas
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── employees.py         # Employee endpoints
│   │   ├── survey.py            # Survey endpoints
│   │   ├── analytics.py         # Alert endpoints
│   │   └── webhooks.py          # Typeform webhooks & processing
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── nlp_processor.py     # SpaCy NLP processing
│   │   │   ├── Text cleaning & tokenization
│   │   │   ├── Keyword extraction
│   │   │   ├── Named entity recognition
│   │   │   ├── Risk flag detection
│   │   │   └── Theme identification
│   │   ├── sentiment_engine.py  # HuggingFace sentiment & emotion
│   │   │   ├── Sentiment analysis
│   │   │   ├── Emotion recognition
│   │   │   └── Health score calculation
│   │   ├── typeform_service.py  # Typeform API integration
│   │   │   ├── Webhook parsing
│   │   │   └── Signature verification
│   │   └── alert_service.py     # Alert management
│   │       ├── Alert creation
│   │       └── Risk assessment
│   │
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py           # Common utility functions
│       └── bias_auditor.py      # AI fairness auditing
│
└── frontend/                    # Next.js Frontend
    ├── package.json             # npm dependencies
    ├── tsconfig.json            # TypeScript configuration
    ├── next.config.js           # Next.js configuration
    ├── tailwind.config.js       # Tailwind CSS theme
    ├── postcss.config.js        # PostCSS setup
    ├── Dockerfile               # Docker container setup
    ├── .gitignore              # Frontend git ignore
    │
    ├── public/                  # Static assets
    │
    └── src/
        ├── globals.css          # Global styles
        │
        ├── types/
        │   └── index.ts         # TypeScript type definitions
        │       ├── Employee, Survey, Alert, Department
        │       ├── SentimentLevel, RiskLevel
        │       └── Dashboard metrics
        │
        ├── lib/
        │   ├── api.ts           # API client
        │   │   ├── employeesApi
        │   │   ├── surveysApi
        │   │   ├── alertsApi
        │   │   └── webhooksApi
        │   └── utils.ts         # Utility functions
        │       ├── Color mapping
        │       └── Formatting
        │
        ├── hooks/
        │   ├── useSentiment.ts  # Survey data hook
        │   ├── useEmployees.ts  # Employee data hook
        │   └── useRealtime.ts   # Real-time updates hook
        │
        ├── components/
        │   ├── ui/
        │   │   ├── Button.tsx     # Button component
        │   │   ├── Card.tsx       # Card layout
        │   │   ├── Badge.tsx      # Badge/status indicator
        │   │   └── Modal.tsx      # Modal dialog
        │   │
        │   ├── charts/
        │   │   ├── SentimentGauge.tsx    # Pie chart gauge
        │   │   ├── EmotionRadar.tsx      # Emotion bar chart
        │   │   ├── TrendLine.tsx         # Trend visualization
        │   │   ├── HeatMap.tsx           # Department heatmap
        │   │   └── DepartmentBar.tsx     # Department metrics
        │   │
        │   ├── dashboard/
        │   │   ├── MetricCard.tsx        # KPI metric display
        │   │   ├── AlertPanel.tsx        # Alert panel
        │   │   ├── FeedbackFeed.tsx      # Feedback feed
        │   │   └── RiskIndicator.tsx     # Risk overview
        │   │
        │   └── layout/
        │       ├── Sidebar.tsx           # Navigation sidebar
        │       ├── Navbar.tsx            # Top navigation
        │       └── PageWrapper.tsx       # Page layout wrapper
        │
        └── app/
            ├── page.tsx                 # Landing page
            ├── layout.tsx               # Root layout
            │
            ├── dashboard/
            │   └── page.tsx             # Dashboard page
            │
            ├── employees/
            │   └── page.tsx             # Employees list page
            │
            ├── surveys/
            │   └── page.tsx             # Surveys page
            │
            └── analytics/
                └── page.tsx             # Analytics page

```

## Directory Statistics

- **Total Directories**: 25+
- **Total Files**: 80+
- **Backend Files**: 35+
- **Frontend Files**: 35+
- **Configuration Files**: 10+
- **Documentation Files**: 8+

## Key Technologies

### Backend Stack
- **FastAPI** - High-performance async web framework
- **SQLAlchemy** - ORM for PostgreSQL
- **Motor** - Async MongoDB driver
- **Celery** - Async task queue
- **HuggingFace Transformers** - AI models
- **SpaCy** - NLP library
- **Pydantic** - Data validation

### Frontend Stack
- **Next.js 14** - React framework
- **React 18** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Recharts** - Data visualization
- **Axios** - HTTP client

### Infrastructure
- **Docker** - Containerization
- **PostgreSQL** - Relational database
- **MongoDB** - Document database
- **Redis** - Caching & queue

### AI/ML
- **cardiffnlp/twitter-roberta** - Sentiment analysis
- **j-hartmann/emotion-english-distilroberta** - Emotion recognition
- **SpaCy** - NLP processing

---

This modular structure allows for:
- ✅ Easy scaling and maintenance
- ✅ Clear separation of concerns
- ✅ Type safety throughout
- ✅ Comprehensive testing
- ✅ Production readiness
