from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="sepsis-sentinel",
    version="0.1.0",
    author="NitinReddy654",
    author_email="NitinReddy654@users.noreply.github.com",
    description="Explainable Multimodal Early-Sepsis Prediction System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/NitinReddy654/Sepsis-Sentinel",
    project_urls={
        "Source": "https://github.com/NitinReddy654/Sepsis-Sentinel",
        "Issues": "https://github.com/NitinReddy654/Sepsis-Sentinel/issues",
    },
    packages=find_packages(),
    py_modules=["cli", "evaluate", "utils"],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Healthcare Industry",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
    ],
    python_requires=">=3.10,<3.12",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.9.0",
            "isort>=5.12.0",
            "mypy>=1.6.0",
            "pre-commit>=3.5.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "sepsis-sentinel=cli:main",
        ],
    },
)
