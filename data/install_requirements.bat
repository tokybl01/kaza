@echo off
echo Installation des dépendances pour le système de gestion des salaires...

REM Activer l'environnement virtuel
call venv\Scripts\activate

REM Mettre à jour pip
python -m pip install --upgrade pip

REM Installer les dépendances une par une
pip install streamlit==1.29.0
pip install pandas==1.5.3
pip install plotly==5.18.0
pip install fpdf2==2.7.8
pip install openpyxl==3.1.2
pip install Pillow==10.1.0
pip install python-dotenv==1.0.0

echo Installation terminée !
pause