#!/usr/bin/env python3
"""
ClassTop Python Plugin SDK
Installation script
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent.parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="classtop-sdk",
    version="1.0.0",
    description="Official ClassTop Plugin SDK for Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="ClassTop Development Team",
    author_email="dev@classtop.example.com",
    url="https://github.com/Zixiao-System/Classtop-SDK",
    project_urls={
        "Bug Tracker": "https://github.com/Zixiao-System/Classtop-SDK/issues",
        "Documentation": "https://docs.classtop.example.com",
        "Source Code": "https://github.com/Zixiao-System/Classtop-SDK",
    },
    packages=find_packages(exclude=["tests", "tests.*", "examples", "examples.*"]),
    python_requires=">=3.10",
    install_requires=[
        "pydantic>=2.0.0",
        "grpcio>=1.50.0",
        "protobuf>=3.20.0",
        "typing-extensions>=4.5.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-asyncio>=0.21",
            "black>=23.0",
            "mypy>=1.0",
            "ruff>=0.1.0",
        ],
        "examples": [
            "requests>=2.28.0",
            "icalendar>=5.0.0",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "License :: OSI Approved :: Mozilla Public License 2.0 (MPL-2.0)",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Typing :: Typed",
    ],
    keywords="classtop plugin sdk framework",
    license="MPL-2.0",
    include_package_data=True,
    zip_safe=False,
)
