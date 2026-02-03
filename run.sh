#!/bin/bash

# Run script for UAF Website Replica

echo ""
echo "============================================"
echo "  UAF University Website Replica"
echo "============================================"
echo ""

# Activate virtual environment
source venv/bin/activate

# Run server
echo "Starting Django development server..."
echo "Visit: http://localhost:8000"
echo "Admin: http://localhost:8000/admin"
echo ""
python manage.py runserver 0.0.0.0:8000
