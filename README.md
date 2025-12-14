# GitHub Repository Evaluator

An intelligent system that evaluates GitHub repositories and provides a comprehensive score, summary, and personalized roadmap for improvement.

## 🎯 Overview

This tool analyzes public GitHub repositories across multiple dimensions:
- **Project Structure & Organization**
- **Documentation Quality**
- **Code Quality & Best Practices**
- **Testing Coverage**
- **Commit History & Consistency**
- **Version Control Practices**
- **Real-world Applicability**

## 🚀 Features

- **Automated Analysis**: Fetches and analyzes repository data using GitHub API
- **Comprehensive Scoring**: 0-100 score with Beginner/Intermediate/Advanced rating
- **Detailed Summary**: Written evaluation highlighting strengths and weaknesses
- **Personalized Roadmap**: Actionable steps tailored to the repository's specific needs
- **Beautiful UI**: Modern, responsive web interface

## 📋 Prerequisites

- Python 3.8+
- pip (Python package manager)
- A web browser

## 🔧 Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd C:\021\Hack
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Set up GitHub Token (for higher rate limits)**
   
   Create a `.env` file in the backend directory:
   ```
   GITHUB_TOKEN=your_github_personal_access_token
   ```
   
   To create a token: GitHub Settings → Developer settings → Personal access tokens → Generate new token
   
   Note: The system works without a token but has stricter rate limits.

## 🏃 Running the Application

### Start the Backend Server

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Run the FastAPI server:**
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at `http://localhost:8000`

### Open the Frontend

1. **Open the frontend HTML file:**
   - Navigate to the `frontend` directory
   - Open `index.html` in your web browser
   - Or use a simple HTTP server:
     ```bash
     cd frontend
     python -m http.server 8080
     ```
     Then open `http://localhost:8080` in your browser

2. **Enter a GitHub repository URL** and click "Evaluate"

## 📊 How It Works

### Analysis Dimensions

1. **Structure Analysis (15% weight)**
   - Folder organization
   - Source code directories
   - Configuration files
   - Documentation folders

2. **Documentation Analysis (20% weight)**
   - README presence and quality
   - Installation instructions
   - Usage examples
   - Contributing guidelines
   - License file

3. **Code Quality (20% weight)**
   - Code file organization
   - .gitignore presence
   - Linting configuration
   - Dependency management

4. **Testing (15% weight)**
   - Test files presence
   - Test directory structure
   - CI/CD configuration

5. **Commits (10% weight)**
   - Commit frequency
   - Commit message quality
   - Development consistency

6. **Version Control (10% weight)**
   - Branch usage
   - Pull requests
   - Releases/tags
   - Issue tracking

7. **Real-world Applicability (10% weight)**
   - Repository description
   - Topic tags
   - Stars and forks

### Scoring Algorithm

The system calculates a weighted score from all dimensions:
- **80-100**: Advanced (Gold)
- **60-79**: Intermediate (Silver)
- **40-59**: Beginner (Bronze)
- **0-39**: Needs Improvement

### Roadmap Generation

The roadmap is dynamically generated based on:
- Specific weaknesses identified in each dimension
- Missing best practices
- Opportunities for improvement
- Tailored to the repository's current state

## 📁 Project Structure

```
Hack/
├── backend/
│   ├── main.py          # FastAPI application
│   └── analyzer.py      # Repository analysis logic
├── frontend/
│   └── index.html       # Web interface
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔍 Example Usage

### Example 1: Well-structured Repository
**Input:** `https://github.com/username/well-structured-project`

**Output:**
- Score: 85/100
- Rating: Advanced
- Summary: "Strong code consistency and folder structure; excellent documentation."
- Roadmap: Focus on advanced improvements like automated quality checks

### Example 2: Beginner Repository
**Input:** `https://github.com/username/beginner-project`

**Output:**
- Score: 45/100
- Rating: Beginner
- Summary: "Basic project structure but needs documentation and testing."
- Roadmap: Add README, create test files, improve folder structure

## 🛠️ API Endpoints

### POST `/evaluate`
Evaluates a GitHub repository.

**Request:**
```json
{
  "url": "https://github.com/username/repository"
}
```

**Response:**
```json
{
  "score": 78,
  "rating": "Intermediate",
  "summary": "Strong code consistency and folder structure; needs more tests and documentation.",
  "roadmap": [
    "Add unit tests",
    "Improve README with project instructions",
    "Introduce CI/CD using GitHub Actions"
  ],
  "details": {
    "structure": {...},
    "documentation": {...},
    ...
  }
}
```

## 🎨 Features

- ✅ Real-time repository analysis
- ✅ Comprehensive scoring system
- ✅ Actionable improvement roadmap
- ✅ Beautiful, responsive UI
- ✅ Detailed metrics breakdown
- ✅ Error handling and validation

## 🔒 Rate Limits

- **Without GitHub Token**: 60 requests/hour per IP
- **With GitHub Token**: 5,000 requests/hour

For production use, it's recommended to use a GitHub personal access token.

## 🐛 Troubleshooting

1. **"Failed to analyze repository"**
   - Check if the repository URL is correct and public
   - Verify GitHub API rate limits
   - Ensure internet connection is active

2. **"Connection refused"**
   - Make sure the backend server is running on port 8000
   - Check if the port is already in use

3. **CORS errors**
   - The backend includes CORS middleware
   - If issues persist, check browser console for specific errors

## 📝 Future Enhancements

- [ ] Support for private repositories (with authentication)
- [ ] Historical analysis and trend tracking
- [ ] Export reports as PDF
- [ ] Comparison between repositories
- [ ] Integration with GitHub webhooks
- [ ] Advanced code quality metrics (cyclomatic complexity, etc.)

## 🤝 Contributing

This is a demonstration project. Feel free to fork and enhance!

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Built as a solution for the GitHub Repository Evaluator challenge.

---

**Note**: This tool is designed to provide constructive feedback to help developers improve their repositories. The scores are indicative and should be used as guidance rather than absolute measures of code quality.

