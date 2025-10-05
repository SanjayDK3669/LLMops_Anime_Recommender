from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()
    
setup(
    name = "ANIME-RECOMENDATION",
    version = "0.1",
    author = "Sandyie",
    packages = find_packages(),
    install_requires = requirements,
)