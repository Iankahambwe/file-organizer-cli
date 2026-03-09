from setuptools import setup

setup(
    name="file-organizer-cli",
    version="1.0",
    py_modules=["organizer"],
    entry_points={
        "console_scripts": [
            "organize=organizer:main"
        ]
    },
)