# 📦 Shubh's Stock Agent - Package Distribution Guide

## 🚀 Quick Installation

### From PyPI (Recommended)
```bash
pip install shubh-stock-agent
```

### From GitHub
```bash
pip install git+https://github.com/yourusername/shubh-stock-agent.git
```

### From Source
```bash
git clone https://github.com/yourusername/shubh-stock-agent.git
cd shubh-stock-agent
pip install -e .
```

## 📱 Usage After Installation

### Command Line Interface
```bash
# Run the Streamlit app
shubh-stock-agent

# Or directly with Python
python -m shubh_stock_agent.app
```

### Python Import
```python
from shubh_stock_agent import main
import streamlit as st

# Run in Streamlit
if __name__ == "__main__":
    main()
```

## 🏗️ Package Structure

```
shubh-stock-agent/
├── shubh_stock_agent/
│   ├── __init__.py          # Package initialization
│   └── app.py              # Main Streamlit application
├── setup.py                 # Package setup (legacy)
├── pyproject.toml          # Modern package configuration
├── MANIFEST.in             # Package file inclusion
├── requirements.txt        # Dependencies
├── LICENSE                 # MIT License
├── README.md              # Documentation
├── QUICK_START.md         # Quick start guide
├── sample_data.md         # Test data examples
├── run.sh                 # Unix launcher
├── run.bat                # Windows launcher
└── .github/workflows/     # CI/CD automation
    └── release.yml        # Release workflow
```

## 🔧 Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/shubh-stock-agent.git
cd shubh-stock-agent
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Development Dependencies
```bash
pip install -e ".[dev]"
```

### 4. Run Tests
```bash
pytest
```

## 📦 Building and Distributing

### Build Package
```bash
# Install build tools
pip install build twine

# Build package
python -m build

# Check distribution
twine check dist/*
```

### Upload to PyPI
```bash
# Upload to Test PyPI first
twine upload --repository testpypi dist/*

# Upload to PyPI
twine upload dist/*
```

## 🏷️ Version Management

### Update Version
1. Update version in:
   - `pyproject.toml`
   - `setup.py`
   - `shubh_stock_agent/__init__.py`

2. Create and push tag:
```bash
git tag v1.0.1
git push origin v1.0.1
```

### Automated Release
The GitHub Actions workflow automatically:
- Tests on multiple Python versions
- Builds the package
- Publishes to PyPI
- Creates GitHub release

## 🔑 Required Secrets

### PyPI Token
1. Go to [PyPI Account Settings](https://pypi.org/manage/account/)
2. Create API token
3. Add to GitHub repository secrets as `PYPI_API_TOKEN`

### GitHub Token
Automatically provided by GitHub Actions

## 📊 Package Metadata

- **Name**: `shubh-stock-agent`
- **Version**: 1.0.0
- **Author**: Subhadeep Mukherjee
- **License**: MIT
- **Python**: >=3.8
- **Framework**: Streamlit
- **Keywords**: stock, investment, finance, analysis

## 🌐 PyPI Page

Once published, your package will be available at:
```
https://pypi.org/project/shubh-stock-agent/
```

## 📈 Installation Statistics

After publishing, you can track:
- Download statistics
- User ratings
- Version adoption
- Geographic distribution

## 🚨 Troubleshooting

### Common Issues

#### Import Error
```bash
# Ensure package is installed
pip install -e .

# Check Python path
python -c "import sys; print(sys.path)"
```

#### Streamlit Not Found
```bash
# Install Streamlit
pip install streamlit

# Check version
streamlit --version
```

#### Build Errors
```bash
# Clean build artifacts
rm -rf build/ dist/ *.egg-info/

# Reinstall build tools
pip install --upgrade build twine
```

## 🔄 Continuous Integration

### GitHub Actions Features
- ✅ Multi-Python testing (3.8, 3.9, 3.10, 3.11)
- ✅ Automated package building
- ✅ PyPI publishing
- ✅ GitHub release creation
- ✅ Dependency validation

### Workflow Triggers
- Push to main branch → Run tests
- Create tag (v*) → Build and publish

## 📝 Contributing

### Development Workflow
1. Fork repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

### Code Quality
- Use Black for formatting
- Run flake8 for linting
- Add type hints with mypy
- Write comprehensive tests

## 🎯 Next Steps

### Immediate Actions
1. Update GitHub username in all files
2. Set up PyPI API token
3. Push to GitHub repository
4. Create first release tag

### Future Enhancements
- Add more financial metrics
- Integrate real-time data
- Machine learning predictions
- Portfolio tracking
- Mobile app version

---

## 🎉 Ready to Publish!

Your package is now ready for distribution on GitHub and PyPI. The automated workflow will handle testing, building, and publishing whenever you create a new version tag.

**📈 Come back tomorrow for fresh picks! 🚀📊**

*Built with ❤️ by Subhadeep Mukherjee*
