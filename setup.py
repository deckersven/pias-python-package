from setuptools import setup, find_packages

setup(
    name="dataanalyticspythonpackage",                      # Name des Packages
    version="0.1.0",                       # Version des Packages
    description="Eine Sammlung nützlicher Funktionen",
    long_description=open("README.md").read(),  # Lies die Beschreibung aus README.md
    long_description_content_type="text/markdown",
    author="Sven Decker",                    # Autor
    author_email="sven.decker@jobrad.org",
    url="",  # URL zu deinem Git-Repo
    packages=find_packages(),              # Alle Pakete automatisch finden
    install_requires=[                     # Abhängigkeiten, falls es welche gibt
        "sqlalchemy",
        "pandas",
        "python-dotenv",
        "psycopg2-binary",
        # Weitere Abhängigkeiten hier auflisten
    ],
    classifiers=[                          # Informationen über das Package
        "Programming Language :: Python :: 3",
        # "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",               # Unterstützte Python-Versionen
)