# Quick Setup Guide

## 🚀 Quick Start (Windows)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   - Double-click `run.bat` OR
   - Run manually:
     ```bash
     cd backend
     python main.py
     ```
     Then open `frontend/index.html` in your browser

## 🚀 Quick Start (Linux/Mac)

1. **Install dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Make run script executable:**
   ```bash
   chmod +x run.sh
   ```

3. **Run the application:**
   ```bash
   ./run.sh
   ```

## 📝 Manual Setup

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start Backend Server
```bash
cd backend
python main.py
```

The server will start on `http://localhost:8000`

### Step 3: Open Frontend
- Open `frontend/index.html` in your web browser
- Or use a simple HTTP server:
  ```bash
  cd frontend
  python -m http.server 8080
  ```
  Then visit `http://localhost:8080`

## 🔑 Optional: GitHub Token Setup

For higher rate limits (5,000 requests/hour instead of 60):

1. Create a GitHub Personal Access Token:
   - Go to https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - Select scopes: `public_repo` (or just `repo` for private repos)
   - Copy the token

2. Create `.env` file in `backend/` directory:
   ```
   GITHUB_TOKEN=your_token_here
   ```

3. Install python-dotenv (already in requirements.txt)

The system will automatically use the token if available.

## ✅ Verify Installation

1. Backend is running: Visit `http://localhost:8000` - you should see:
   ```json
   {"message": "GitHub Repository Evaluator API", "version": "1.0.0"}
   ```

2. Frontend works: Open `frontend/index.html` and try evaluating a repository like:
   - `https://github.com/octocat/Hello-World`
   - Any public GitHub repository

## 🐛 Troubleshooting

### "Module not found" errors
- Make sure you installed requirements: `pip install -r requirements.txt`
- Use `pip3` instead of `pip` on some systems

### "Port already in use"
- Another process is using port 8000
- Change port in `backend/main.py`: `uvicorn.run(app, host="0.0.0.0", port=8001)`
- Update frontend API_URL in `frontend/index.html`

### "Cannot connect to backend"
- Make sure backend server is running
- Check if firewall is blocking port 8000
- Verify the API URL in frontend matches backend port

### Rate limit errors
- Get a GitHub token (see above)
- Wait for rate limit to reset (1 hour)
- Use the token in `.env` file

## 📚 Next Steps

- Read `README.md` for detailed documentation
- Try evaluating different repositories
- Check the detailed metrics in the results

