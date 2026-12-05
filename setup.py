from setuptools import setup, find_packages

setup(
    name="RadioTR",
    version="3.0.0",
    description="İnternet Radyo Oynatıcısı",
    packages=find_packages(),
    install_requires=[
        "PyQt6>=6.0.0",
        "python-vlc>=3.0.0",
        "numpy>=1.20",
    ],
    author="Erkan Işık",
    author_email="erkanisik@yahoo.com",
    url="https://github.com/erkanisik1/RadioTR",
)
