from setuptools import setup, find_packages

setup(
    name="todo-app",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "rich>=13.0.0",
    ],
    entry_points={
        'console_scripts': [
            'todo-app=todo_app.main:main',
        ],
    },
)