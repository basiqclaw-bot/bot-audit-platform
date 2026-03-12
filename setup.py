from setuptools import setup, find_packages

setup(
    name="bot-audit-platform",
    version="0.1.0",
    description="Bot audit, governance & state platform",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "anthropic>=0.21.0",
        "requests>=2.28.0",
    ],
)
