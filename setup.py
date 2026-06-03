from setuptools import setup, find_packages

setup(
    name="whatlang",
    version="1.0.0",
    description="CLI tool to detect the natural language of any text input",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="miasus-agentic",
    url="https://github.com/miasus-agentic/whatlang",
    packages=find_packages(),
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "whatlang=whatlang.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Text Processing :: Linguistic",
    ],
)
