# Example Usage

## Example 1: Well-Structured Repository

**Input:**
```
https://github.com/octocat/Hello-World
```

**Expected Output:**
- **Score:** 65-85/100
- **Rating:** Intermediate to Advanced
- **Summary:** "Repository has good structure and documentation. Active development with regular commits."
- **Roadmap:** 
  - Add more comprehensive tests
  - Set up CI/CD pipeline
  - Add contributing guidelines

## Example 2: Beginner Repository

**Input:**
```
https://github.com/username/simple-project
```

**Expected Output:**
- **Score:** 30-50/100
- **Rating:** Beginner or Needs Improvement
- **Summary:** "Basic project structure but lacks documentation and testing."
- **Roadmap:**
  - Create comprehensive README.md
  - Add unit tests
  - Organize files into folders
  - Add .gitignore file
  - Set up dependency management

## Example 3: Advanced Repository

**Input:**
```
https://github.com/username/well-maintained-project
```

**Expected Output:**
- **Score:** 80-95/100
- **Rating:** Advanced
- **Summary:** "Excellent project structure, comprehensive documentation, and active development."
- **Roadmap:**
  - Consider adding automated code quality checks
  - Add more integration tests
  - Contribute to open-source or share the project

## Testing the API Directly

### Using curl:

```bash
curl -X POST "http://localhost:8000/evaluate" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/octocat/Hello-World"}'
```

### Using Python:

```python
import requests

response = requests.post(
    "http://localhost:8000/evaluate",
    json={"url": "https://github.com/octocat/Hello-World"}
)

result = response.json()
print(f"Score: {result['score']}/100")
print(f"Rating: {result['rating']}")
print(f"Summary: {result['summary']}")
print("Roadmap:")
for item in result['roadmap']:
    print(f"  - {item}")
```

### Using JavaScript (fetch):

```javascript
fetch('http://localhost:8000/evaluate', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    url: 'https://github.com/octocat/Hello-World'
  })
})
.then(response => response.json())
.then(data => {
  console.log('Score:', data.score);
  console.log('Rating:', data.rating);
  console.log('Summary:', data.summary);
  console.log('Roadmap:', data.roadmap);
});
```

## Understanding the Scores

### Score Breakdown by Dimension:

1. **Structure (15% weight)**
   - Folder organization
   - Source directories
   - Configuration files

2. **Documentation (20% weight)**
   - README quality
   - Installation instructions
   - Usage examples

3. **Code Quality (20% weight)**
   - Code organization
   - Linting setup
   - Dependency management

4. **Testing (15% weight)**
   - Test files
   - CI/CD setup

5. **Commits (10% weight)**
   - Commit frequency
   - Message quality

6. **Version Control (10% weight)**
   - Branch usage
   - Pull requests
   - Releases

7. **Real-world Applicability (10% weight)**
   - Description
   - Topics
   - Stars/forks

### Rating Scale:

- **80-100:** Advanced (Gold) - Production-ready, well-maintained
- **60-79:** Intermediate (Silver) - Good structure, needs some improvements
- **40-59:** Beginner (Bronze) - Basic setup, significant improvements needed
- **0-39:** Needs Improvement - Major work required

## Tips for Better Scores

1. **Add a comprehensive README**
   - Project description
   - Installation instructions
   - Usage examples
   - Contributing guidelines

2. **Organize your code**
   - Use folders (src/, tests/, docs/)
   - Separate concerns

3. **Add tests**
   - Unit tests
   - Integration tests
   - Test directory

4. **Use version control best practices**
   - Feature branches
   - Pull requests
   - Meaningful commit messages

5. **Set up CI/CD**
   - GitHub Actions
   - Automated testing

6. **Add configuration files**
   - .gitignore
   - Linting configs
   - Dependency management

