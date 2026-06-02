#!/bin/bash

# Health check script for SENTRA services

BACKEND_URL="http://localhost:8000"
FRONTEND_URL="http://localhost:3000"

echo "🔍 Checking SENTRA Services..."
echo ""

# Check Backend
echo "Backend API:"
if curl -s "$BACKEND_URL/health" > /dev/null 2>&1; then
    STATUS=$(curl -s "$BACKEND_URL/health" | grep -o '"status":"[^"]*' | cut -d'"' -f4)
    echo "✅ Backend: $STATUS"
else
    echo "❌ Backend: DOWN"
fi

# Check Frontend
echo ""
echo "Frontend:"
if curl -s -L "$FRONTEND_URL" > /dev/null 2>&1; then
    echo "✅ Frontend: UP"
else
    echo "❌ Frontend: DOWN"
fi

# Check Database Connections
echo ""
echo "Databases:"
if docker-compose exec -T postgres pg_isready -U sentra_admin > /dev/null 2>&1; then
    echo "✅ PostgreSQL: Connected"
else
    echo "❌ PostgreSQL: Connection failed"
fi

if docker-compose exec -T mongo mongosh --eval "db.runCommand('ping')" > /dev/null 2>&1; then
    echo "✅ MongoDB: Connected"
else
    echo "❌ MongoDB: Connection failed"
fi

if docker-compose exec -T redis redis-cli ping > /dev/null 2>&1; then
    echo "✅ Redis: Connected"
else
    echo "❌ Redis: Connection failed"
fi

echo ""
echo "✨ Health check complete"
