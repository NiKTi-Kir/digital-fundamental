"""
setup.py
Файл установки пакета library.
Позволяет установить проект командой: pip install .
"""
from setuptools import setup, find_packages

setup(
    name="library",
    version="1.0.0",
    description="Система управления библиотекой",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Kirillov_Nikita_4750601/50001",
    author_email="your@email.com",
    url="https://github.com/your-username/library_project",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[],  # зависимости (у нас нет внешних)
    extras_require={
        "gui": ["tkinter"],  # опциональные зависимости
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Education",
    ],
    entry_points={
        "console_scripts": [
            "library=example.example:main",  # команда library после установки
        ],
    },
)
