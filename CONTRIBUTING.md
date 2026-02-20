# Contributing Guide

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch

```bash
git clone https://github.com/your-username/personal-health-coach.git
cd personal-health-coach
git checkout -b feature/your-feature-name
```

## Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies (including dev dependencies)
pip install -r requirements.txt
pip install pytest pytest-cov black flake8 mypy

# Run tests
pytest tests/ -v

# Run with auto-reload
python main.py
```

## Code Style

### Formatting

Use Black for code formatting:

```bash
black src/ tests/
```

### Linting

Use Flake8 for code quality:

```bash
flake8 src/ tests/ --max-line-length=100
```

### Type Checking

Use mypy for type hints:

```bash
mypy src/
```

## Testing

### Writing Tests

1. Create test file in `tests/` directory
2. Follow naming convention: `test_*.py`
3. Use descriptive test names

```python
def test_nutrition_recommendations_generation():
    """Test that nutrition recommendations are generated correctly"""
    agent = NutritionAgent(user_profile, historical_data)
    recommendations = agent.generate_recommendations()
    
    assert len(recommendations) > 0
    assert all(hasattr(r, 'title') for r in recommendations)
```

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_agents.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run with coverage and show missing lines
pytest tests/ --cov=src --cov-report=term-missing
```

## Commit Messages

Follow conventional commits:

```
feat: Add new nutrition agent feature
fix: Fix anomaly detection algorithm
docs: Update README with new API endpoints
test: Add tests for sleep agent
refactor: Reorganize goal framework
```

## Pull Requests

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Create descriptive PR title and description
5. Request review from maintainers

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] Manual testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] Tests pass
- [ ] No new warnings
```

## Project Structure

```
personal-health-coach/
├── src/
│   ├── agents/        # Health recommendation agents
│   ├── apis/          # Wearable API integrations
│   ├── models/        # Data models
│   └── utils/         # Utility functions
├── tests/             # Test suite
├── dashboard/         # Web dashboard
├── main.py            # FastAPI application
├── config.py          # Configuration
└── requirements.txt   # Dependencies
```

## Adding New Features

### Step 1: Create Feature Branch
```bash
git checkout -b feature/new-feature
```

### Step 2: Implement Feature
Add code following project structure and style guidelines

### Step 3: Write Tests
```bash
# Create test file
touch tests/test_new_feature.py

# Add comprehensive tests
```

### Step 4: Run Tests
```bash
pytest tests/test_new_feature.py -v
```

### Step 5: Update Documentation
- Update README if needed
- Add docstrings to functions
- Update API documentation

### Step 6: Commit and Push
```bash
git add .
git commit -m "feat: Implement new feature"
git push origin feature/new-feature
```

### Step 7: Create Pull Request
Go to GitHub and create PR with description

## Bug Reports

Include:
- Description of bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots if applicable
- Environment (OS, Python version, etc.)

## Feature Requests

Include:
- Clear description of desired feature
- Use case/motivation
- Proposed implementation (optional)
- Related issues/PRs (if any)

## Documentation

### Code Documentation

Use docstrings following Google style:

```python
def analyze_health_data(user_id: str, days: int = 30) -> Dict:
    """
    Analyze user health data for the specified period.
    
    Args:
        user_id: Unique user identifier
        days: Number of days to analyze (default: 30)
    
    Returns:
        Dictionary containing analysis results with keys:
        - trends: List of trend data
        - anomalies: List of detected anomalies
        - summary: Overall health summary
    
    Raises:
        ValueError: If user_id is invalid
        DatabaseError: If data retrieval fails
    """
```

## Performance Optimization

When contributing optimizations:

1. Measure baseline performance
2. Implement optimization
3. Measure new performance
4. Document improvement in PR

```python
# Example: Benchmark before and after
import time

start = time.time()
# Original implementation
end = time.time()
print(f"Original: {end - start:.4f}s")

start = time.time()
# Optimized implementation
end = time.time()
print(f"Optimized: {end - start:.4f}s")
```

## Security

### Reporting Security Issues

DO NOT open public issues for security vulnerabilities.

Email: security@healthcoach.ai

Include:
- Description of vulnerability
- Steps to reproduce
- Impact assessment
- Proposed fix (if available)

### Security Guidelines

- Never commit API keys or secrets
- Use environment variables for sensitive data
- Validate and sanitize all user inputs
- Follow OWASP guidelines

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Python Best Practices](https://pep8.org/)
- [Git Workflow](https://git-scm.com/book/en/v2)
- [Contributing to Open Source](https://guides.github.com/activities/contributing-to-open-source/)

## Community

Join our community:
- GitHub Discussions
- Discord Server
- Email: community@healthcoach.ai

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
