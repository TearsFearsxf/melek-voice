from setuptools import setup, find_packages
import os

this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="melek-voice",
    version="1.0.0",
    author="Melek AI Development",
    description="melek-voice (Meleğin Ses Telleri) - Melek Yapay Zeka Asistanı Ses Sentezleyici",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "melek_voice": [
            "assets/config.json",
            "assets/onnx/*.onnx",
            "assets/onnx/*.json",
            "assets/voice_styles/*.json",
        ]
    },
    install_requires=[
        "pygame",
        "supertonic",
        "numpy"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)
