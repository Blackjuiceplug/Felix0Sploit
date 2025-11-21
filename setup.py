from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="felixsploit-sms",
    version="2.0.0",
    author="BlackjuicePlug",
    description="Professional SMS Broadcast Tool - Multi-Provider",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/felixsploit-sms",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        "requests>=2.31.0",
        "termcolor>=2.3.0",
        "colorama>=0.4.6",
        "pystyle>=2.9",
    ],
    entry_points={
        "console_scripts": [
            "felixsploit=felixsploit:main",
        ],
    },
)