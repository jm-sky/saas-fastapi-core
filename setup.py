"""Setup configuration for fastapi-core package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="fastapi-core",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Reusable core functionality for FastAPI microservices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/fastapi-core",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    python_requires=">=3.11",
    install_requires=[
        "fastapi>=0.118.0",
        "uvicorn[standard]>=0.24.0",
        "passlib>=1.7.4",
        "bcrypt>=4.0.1",
        "PyJWT>=2.10.1",
        "slowapi>=0.1.9",
        "pydantic>=2.11.10",
        "pydantic-settings>=2.11.0",
        "python-dotenv>=1.1.1",
    ],
)
