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
    entry_points={
        "console_scripts": [
            "radiotr=player_v3:main",
        ],
    },
    author="Erkan Işık",
    author_email="erkanisik1@example.com",
    url="https://github.com/erkanisik1/RadioTR",
    scripts=["player-v3.py"],
)