from setuptools import setup, find_packages

# with open("requirement.txt") as f:
#     requirements = [line.strip() for line in f.read().splitlines() if line.startswith("#")]
with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name= "Daraz-Smartphone_Recommender",
    author="Mushrat",
    version="0.1",
    description="Daraz Smartphone Recommender using RAG",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.8",
)