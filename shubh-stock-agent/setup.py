from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()
    return long_description

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        requirements = fh.read().splitlines()
    return requirements

setup(
    name="shubh-stock-agent",
    version="1.0.0",
    author="Subhadeep Mukherjee",
    author_email="subhadeep.mukherjee@example.com",
    description="A smart stock advisor dashboard that analyzes pasted financial summaries and provides investment recommendations",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/shubh-stock-agent",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business :: Financial :: Investment",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Framework :: Streamlit",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
        ],
    },
    entry_points={
        "console_scripts": [
            "shubh-stock-agent=shubh_stock_agent.app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "shubh_stock_agent": ["*.md", "*.txt", "*.sh", "*.bat"],
    },
    keywords="stock, investment, finance, analysis, recommendations, streamlit, dashboard",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/shubh-stock-agent/issues",
        "Source": "https://github.com/yourusername/shubh-stock-agent",
        "Documentation": "https://github.com/yourusername/shubh-stock-agent#readme",
    },
)
