#!/bin/bash

# SENTRA Initialization Script
# Prepares development environment

set -e

echo "🚀 Initializing SENTRA Project..."

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 1. Create .env file from example
if [ ! -f .env ]; then
    echo -e "${BLUE}📝 Creating .env file${NC}"
    cp .env.example .env
    echo -e "${GREEN}✅ .env file created${NC}"
else
    echo -e "${YELLOW}ℹ️  .env file already exists${NC}"
fi

# 2. Build Docker images
echo -e "${BLUE}🐳 Building Docker images...${NC}"
docker-compose build

# 3. Start services
echo -e "${BLUE}🚀 Starting services...${NC}"
docker-compose up -d

# 4. Wait for services to be ready
echo -e "${BLUE}⏳ Waiting for services to be ready...${NC}"
sleep 15

# 5. Check services
echo -e "${BLUE}✔️  Checking services...${NC}"
docker-compose ps

echo -e "${GREEN}✅ SENTRA is ready!${NC}"
echo ""
echo "📍 Access points:"
echo "  - Backend API: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - Frontend: http://localhost:3000"
echo ""
echo "🛑 To stop services: docker-compose down"
echo "📋 To view logs: docker-compose logs -f [service]"
