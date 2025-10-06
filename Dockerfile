# Étape 1 : Image de base
FROM python:3.11-slim
# Étape 2 : Définir le répertoire de travail
WORKDIR /app
# Étape 3 : Copier les fichiers
COPY . /app
# Étape 4 : Installer les dépendances
RUN pip install --no-cache-dir flask psutil
# Étape 5 : Exposer le port
EXPOSE 5000
# Étape 6 : Lancer l’application
CMD ["python", "app.py"]
