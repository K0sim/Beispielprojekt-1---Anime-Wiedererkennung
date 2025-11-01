# Projektstruktur, Allgemeiner Aufbau 

from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Anime-Wiedererkennung",
    version="0.1",
    author="Kasim",
    packages=find_packages(),
    install_requires = requirements,
)

