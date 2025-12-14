#!/bin/bash

echo "Starting GitHub Repository Evaluator..."
echo ""
echo "Starting backend server..."
cd backend
python3 main.py &
BACKEND_PID=$!
sleep 3
echo ""
echo "Backend server started on http://localhost:8000"
echo ""
echo "Opening frontend in browser..."
cd ..
if command -v xdg-open > /dev/null; then
    xdg-open frontend/index.html
elif command -v open > /dev/null; then
    open frontend/index.html
fi
echo ""
echo "Application is ready!"
echo ""
echo "Backend PID: $BACKEND_PID"
echo "To stop the server, run: kill $BACKEND_PID"
echo ""

