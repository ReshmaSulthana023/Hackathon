import re
from github import Github
from typing import Dict, List, Optional
import os

class RepositoryAnalyzer:
    def __init__(self):
        # Initialize GitHub API - using token if available, otherwise unauthenticated
        github_token = os.getenv("GITHUB_TOKEN", None)
        if github_token:
            self.github = Github(github_token)
        else:
            self.github = Github()  # Unauthenticated (rate limited)
    
    def extract_repo_info(self, url: str) -> tuple:
        """Extract owner and repo name from GitHub URL."""
        # Clean URL - remove trailing slashes and fragments
        url = url.strip().rstrip('/')
        url = url.split('#')[0].split('?')[0]  # Remove fragments and query params
        
        # Handle various URL formats
        patterns = [
            r'github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$',  # Standard format
            r'github\.com/([^/]+)/([^/]+?)(?:/.*)?$',      # With path
            r'github\.com/([^/]+)/([^/]+)',                # Basic format
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                owner, repo = match.groups()
                repo = repo.rstrip('/').rstrip('.git')
                if owner and repo:
                    return owner, repo
        
        raise ValueError(f"Invalid GitHub URL format: {url}. Expected format: https://github.com/owner/repo")
    
    def analyze(self, url: str) -> Dict:
        """Main analysis function that returns score, summary, and roadmap."""
        try:
            owner, repo_name = self.extract_repo_info(url)
            repo = self.github.get_repo(f"{owner}/{repo_name}")
            
            # Collect all metrics
            metrics = {
                'structure': self.analyze_structure(repo),
                'documentation': self.analyze_documentation(repo),
                'code_quality': self.analyze_code_quality(repo),
                'testing': self.analyze_testing(repo),
                'commits': self.analyze_commits(repo),
                'version_control': self.analyze_version_control(repo),
                'real_world_applicability': self.analyze_applicability(repo)
            }
            
            # Calculate overall score
            score, rating = self.calculate_score(metrics)
            
            # Generate summary
            summary = self.generate_summary(metrics)
            
            # Generate roadmap
            roadmap = self.generate_roadmap(metrics, score)
            
            return {
                'score': score,
                'rating': rating,
                'summary': summary,
                'roadmap': roadmap,
                'details': metrics
            }
            
        except Exception as e:
            raise Exception(f"Failed to analyze repository: {str(e)}")
    
    def analyze_structure(self, repo) -> Dict:
        """Analyze project structure and organization."""
        try:
            contents = repo.get_contents("")
            files = []
            folders = []
            has_src = False
            has_config = False
            has_docs = False
            
            while contents:
                file_content = contents.pop(0)
                if file_content.type == "dir":
                    folders.append(file_content.name)
                    if file_content.name.lower() in ['src', 'lib', 'app']:
                        has_src = True
                    if file_content.name.lower() in ['docs', 'documentation']:
                        has_docs = True
                    if file_content.name.lower() in ['config', 'configuration']:
                        has_config = True
                else:
                    files.append(file_content.name)
            
            # Check for common config files
            config_files = [f for f in files if any(ext in f.lower() for ext in ['.json', '.yaml', '.yml', '.toml', '.ini', '.env'])]
            has_config = has_config or len(config_files) > 0
            
            score = 0
            issues = []
            strengths = []
            
            if len(folders) > 0:
                score += 20
                strengths.append("Has organized folder structure")
            else:
                issues.append("No folder organization")
            
            if has_src:
                score += 15
                strengths.append("Has source code directory")
            else:
                issues.append("Missing dedicated source directory")
            
            if has_config:
                score += 10
                strengths.append("Has configuration files")
            
            if has_docs:
                score += 10
                strengths.append("Has documentation folder")
            
            if len(files) > 10:
                score += 5
            elif len(files) < 3:
                issues.append("Very few files in repository")
            
            return {
                'score': min(score, 100),
                'folders': len(folders),
                'files': len(files),
                'has_src': has_src,
                'has_config': has_config,
                'has_docs': has_docs,
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_documentation(self, repo) -> Dict:
        """Analyze README and documentation quality."""
        try:
            score = 0
            issues = []
            strengths = []
            
            # Check for README
            try:
                readme = repo.get_readme()
                readme_content = readme.decoded_content.decode('utf-8')
                
                score += 30
                strengths.append("Has README file")
                
                # Check README quality
                has_title = bool(re.search(r'^#\s+', readme_content, re.MULTILINE))
                has_description = len(readme_content) > 100
                has_installation = bool(re.search(r'(install|setup|getting started)', readme_content, re.I))
                has_usage = bool(re.search(r'(usage|example|how to)', readme_content, re.I))
                
                if has_title:
                    score += 10
                if has_description:
                    score += 10
                    strengths.append("README has description")
                else:
                    issues.append("README lacks detailed description")
                
                if has_installation:
                    score += 15
                    strengths.append("README includes installation instructions")
                else:
                    issues.append("README missing installation/setup instructions")
                
                if has_usage:
                    score += 10
                    strengths.append("README includes usage examples")
                else:
                    issues.append("README missing usage examples")
                
                # Check for other documentation
                try:
                    repo.get_contents("CONTRIBUTING.md")
                    score += 10
                    strengths.append("Has CONTRIBUTING.md")
                except:
                    pass
                
                try:
                    repo.get_contents("LICENSE")
                    score += 5
                    strengths.append("Has LICENSE file")
                except:
                    pass
                
            except Exception:
                score = 0
                issues.append("Missing README.md file")
            
            return {
                'score': min(score, 100),
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_code_quality(self, repo) -> Dict:
        """Analyze code quality indicators."""
        try:
            score = 0
            issues = []
            strengths = []
            languages = {}
            total_size = 0
            
            # Get repository languages
            try:
                languages = repo.get_languages()
                total_size = sum(languages.values())
            except:
                pass
            
            # Analyze file structure
            try:
                contents = self._get_all_files(repo, "")
                code_files = [f for f in contents if self._is_code_file(f)]
                
                if len(code_files) > 0:
                    score += 20
                    strengths.append(f"Contains {len(code_files)} code files")
                else:
                    issues.append("No code files found")
                
                # Check for common best practices
                has_gitignore = any('gitignore' in f.lower() for f in contents)
                if has_gitignore:
                    score += 10
                    strengths.append("Has .gitignore file")
                else:
                    issues.append("Missing .gitignore file")
                
                # Check for linting configs
                lint_configs = [f for f in contents if any(x in f.lower() for x in ['.eslintrc', '.pylintrc', 'pom.xml', 'tsconfig.json', 'webpack.config'])]
                if lint_configs:
                    score += 15
                    strengths.append("Has linting/configuration files")
                else:
                    issues.append("No linting configuration found")
                
                # Check for code organization
                has_package_json = any('package.json' in f.lower() for f in contents)
                has_requirements = any('requirements.txt' in f.lower() or 'Pipfile' in f.lower() or 'pyproject.toml' in f.lower() for f in contents)
                has_dependencies = has_package_json or has_requirements
                
                if has_dependencies:
                    score += 15
                    strengths.append("Has dependency management")
                else:
                    issues.append("Missing dependency management file")
                
            except Exception as e:
                issues.append(f"Error analyzing code: {str(e)}")
            
            return {
                'score': min(score, 100),
                'languages': languages,
                'total_code_size': total_size,
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_testing(self, repo) -> Dict:
        """Analyze test coverage and testing practices."""
        try:
            score = 0
            issues = []
            strengths = []
            
            try:
                contents = self._get_all_files(repo, "")
                test_files = [f for f in contents if self._is_test_file(f)]
                
                if len(test_files) > 0:
                    score += 40
                    strengths.append(f"Has {len(test_files)} test file(s)")
                else:
                    issues.append("No test files found")
                    score = 0
                
                # Check for test directories
                has_test_dir = any('test' in f.lower() or 'spec' in f.lower() for f in contents)
                if has_test_dir:
                    score += 20
                    strengths.append("Has dedicated test directory")
                
                # Check for CI/CD that might run tests
                has_ci = any('.github' in f.lower() or 'ci' in f.lower() or 'workflow' in f.lower() for f in contents)
                if has_ci:
                    score += 20
                    strengths.append("Has CI/CD configuration")
                else:
                    issues.append("No CI/CD pipeline found")
                
            except Exception as e:
                issues.append(f"Error analyzing tests: {str(e)}")
            
            return {
                'score': min(score, 100),
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_commits(self, repo) -> Dict:
        """Analyze commit history and consistency."""
        try:
            score = 0
            issues = []
            strengths = []
            
            commits = list(repo.get_commits()[:50])  # Last 50 commits
            
            if len(commits) == 0:
                issues.append("No commits found")
                return {'score': 0, 'issues': issues, 'strengths': strengths}
            
            score += 20
            strengths.append(f"Has {len(commits)} recent commits")
            
            # Analyze commit messages
            meaningful_commits = 0
            for commit in commits[:20]:
                message = commit.commit.message
                if len(message) > 10 and not message.startswith('Merge'):
                    meaningful_commits += 1
            
            if meaningful_commits > 10:
                score += 20
                strengths.append("Has meaningful commit messages")
            else:
                issues.append("Commit messages could be more descriptive")
            
            # Check commit frequency (rough estimate)
            if len(commits) > 20:
                score += 20
                strengths.append("Active development with regular commits")
            elif len(commits) > 5:
                score += 10
            else:
                issues.append("Very few commits")
            
            return {
                'score': min(score, 100),
                'total_commits': len(commits),
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_version_control(self, repo) -> Dict:
        """Analyze version control best practices."""
        try:
            score = 0
            issues = []
            strengths = []
            
            # Check for branches
            branches = list(repo.get_branches())
            if len(branches) > 1:
                score += 25
                strengths.append(f"Uses multiple branches ({len(branches)} branches)")
            else:
                issues.append("Only using main/master branch")
            
            # Check for pull requests
            try:
                pulls = list(repo.get_pulls(state='all')[:10])
                if len(pulls) > 0:
                    score += 25
                    strengths.append("Uses pull requests")
                else:
                    issues.append("No pull requests found")
            except:
                pass
            
            # Check for releases
            try:
                releases = list(repo.get_releases()[:5])
                if len(releases) > 0:
                    score += 25
                    strengths.append("Has releases/tags")
                else:
                    issues.append("No releases or tags found")
            except:
                pass
            
            # Check for issues enabled
            if repo.has_issues:
                score += 15
                strengths.append("Issues tracking enabled")
            else:
                issues.append("Issues tracking disabled")
            
            return {
                'score': min(score, 100),
                'branches': len(branches),
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 0, 'error': str(e)}
    
    def analyze_applicability(self, repo) -> Dict:
        """Analyze real-world applicability and usefulness."""
        try:
            score = 50  # Base score
            issues = []
            strengths = []
            
            # Check description
            if repo.description and len(repo.description) > 20:
                score += 15
                strengths.append("Repository has description")
            else:
                issues.append("Repository lacks description")
            
            # Check for topics/tags
            topics = repo.get_topics()
            if len(topics) > 0:
                score += 15
                strengths.append(f"Has {len(topics)} topic tags")
            else:
                issues.append("No topic tags")
            
            # Check stars and forks (indicator of usefulness)
            if repo.stargazers_count > 0:
                score += 10
                strengths.append(f"Has {repo.stargazers_count} stars")
            if repo.forks_count > 0:
                score += 10
                strengths.append(f"Has {repo.forks_count} forks")
            
            return {
                'score': min(score, 100),
                'issues': issues,
                'strengths': strengths
            }
        except Exception as e:
            return {'score': 50, 'error': str(e)}
    
    def calculate_score(self, metrics: Dict) -> tuple:
        """Calculate overall score from all metrics."""
        weights = {
            'structure': 0.15,
            'documentation': 0.20,
            'code_quality': 0.20,
            'testing': 0.15,
            'commits': 0.10,
            'version_control': 0.10,
            'real_world_applicability': 0.10
        }
        
        total_score = 0
        for key, weight in weights.items():
            if key in metrics and 'score' in metrics[key]:
                total_score += metrics[key]['score'] * weight
        
        score = int(total_score)
        
        # Determine rating
        if score >= 80:
            rating = "Advanced"
        elif score >= 60:
            rating = "Intermediate"
        elif score >= 40:
            rating = "Beginner"
        else:
            rating = "Needs Improvement"
        
        return score, rating
    
    def generate_summary(self, metrics: Dict) -> str:
        """Generate a written summary of the repository evaluation."""
        strengths = []
        weaknesses = []
        
        # Collect strengths and weaknesses from all metrics
        for key, metric in metrics.items():
            if 'strengths' in metric:
                strengths.extend(metric['strengths'])
            if 'issues' in metric:
                weaknesses.extend(metric['issues'])
        
        summary_parts = []
        
        if strengths:
            summary_parts.append(f"Strengths: {', '.join(strengths[:3])}.")
        
        if weaknesses:
            summary_parts.append(f"Areas for improvement: {', '.join(weaknesses[:3])}.")
        
        if not summary_parts:
            summary_parts.append("Repository analysis completed.")
        
        return " ".join(summary_parts)
    
    def generate_roadmap(self, metrics: Dict, score: int) -> List[str]:
        """Generate personalized roadmap with actionable steps."""
        roadmap = []
        
        # Structure improvements
        if metrics['structure']['score'] < 60:
            if not metrics['structure'].get('has_src', False):
                roadmap.append("Create a dedicated 'src' or 'lib' directory for source code")
            if metrics['structure'].get('folders', 0) == 0:
                roadmap.append("Organize files into logical folders (e.g., src/, tests/, docs/)")
        
        # Documentation improvements
        if metrics['documentation']['score'] < 70:
            if "Missing README.md" in metrics['documentation'].get('issues', []):
                roadmap.append("Create a comprehensive README.md with project overview, installation instructions, and usage examples")
            else:
                roadmap.append("Enhance README.md with detailed setup instructions, usage examples, and contribution guidelines")
            roadmap.append("Add CONTRIBUTING.md to guide contributors")
            roadmap.append("Add a LICENSE file to specify project licensing")
        
        # Code quality improvements
        if metrics['code_quality']['score'] < 70:
            if "Missing .gitignore" in metrics['code_quality'].get('issues', []):
                roadmap.append("Add .gitignore file to exclude unnecessary files from version control")
            if "No linting configuration" in metrics['code_quality'].get('issues', []):
                roadmap.append("Set up linting tools (ESLint, Pylint, etc.) and add configuration files")
            if "Missing dependency management" in metrics['code_quality'].get('issues', []):
                roadmap.append("Add dependency management file (package.json, requirements.txt, etc.)")
        
        # Testing improvements
        if metrics['testing']['score'] < 50:
            roadmap.append("Write unit tests for core functionality")
            roadmap.append("Create a dedicated 'tests' or 'spec' directory")
            roadmap.append("Set up CI/CD pipeline (GitHub Actions) to run tests automatically")
        
        # Version control improvements
        if metrics['version_control']['score'] < 60:
            if "Only using main/master branch" in metrics['version_control'].get('issues', []):
                roadmap.append("Use feature branches for new development (e.g., feature/new-feature)")
            if "No pull requests found" in metrics['version_control'].get('issues', []):
                roadmap.append("Use pull requests for code review before merging")
            if "No releases or tags found" in metrics['version_control'].get('issues', []):
                roadmap.append("Create releases/tags for version milestones")
        
        # Commit improvements
        if metrics['commits']['score'] < 60:
            roadmap.append("Commit regularly with meaningful commit messages (e.g., 'feat: add user authentication')")
            roadmap.append("Follow conventional commit message format")
        
        # General improvements for high scores
        if score >= 80:
            roadmap.append("Consider adding automated code quality checks (SonarQube, CodeClimate)")
            roadmap.append("Add more comprehensive integration tests")
            roadmap.append("Consider contributing to open-source or sharing the project")
        
        # If no specific issues, provide general guidance
        if not roadmap:
            roadmap.append("Maintain current code quality standards")
            roadmap.append("Continue regular commits and documentation updates")
            roadmap.append("Consider adding more advanced features or optimizations")
        
        return roadmap[:10]  # Limit to 10 items
    
    def _get_all_files(self, repo, path: str) -> List[str]:
        """Recursively get all file paths in repository."""
        files = []
        try:
            contents = repo.get_contents(path)
            for content in contents:
                if content.type == "dir":
                    files.extend(self._get_all_files(repo, content.path))
                else:
                    files.append(content.path)
        except:
            pass
        return files
    
    def _is_code_file(self, filename: str) -> bool:
        """Check if file is a code file."""
        code_extensions = ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.cs', '.go', '.rs', '.rb', '.php', '.swift', '.kt', '.scala', '.jsx', '.tsx', '.vue', '.html', '.css']
        return any(filename.endswith(ext) for ext in code_extensions)
    
    def _is_test_file(self, filename: str) -> bool:
        """Check if file is a test file."""
        test_indicators = ['test', 'spec', '__test__', '__tests__']
        filename_lower = filename.lower()
        return any(indicator in filename_lower for indicator in test_indicators) and self._is_code_file(filename)

