from setuptools import setup, find_packages
from typing import List

def get_requirements(file_path: str) -> List[str]:
    requirements_list: List[str] = []
    try:
        with open('requirements.txt') as file:
            requirements_list = file.readlines()
            requirements_list = [requirement.replace("\n", "") 
                                for requirement in requirements_list]
    except FileNotFoundError:
        print("requirements.txt file not found.")
    return requirements_list

print(get_requirements())
setup(
    name='AI-Trip-Planner',
    version='0.0.1',
    author='Ajay',
    packages=find_packages(),
    install_requires=get_requirements()
)
