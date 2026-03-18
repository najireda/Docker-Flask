FROM python:3.9-alpine
WORKDIR /app
# On installe les outils
RUN pip install flask redis
# On copie explicitement le fichier du PC vers le dossier /app du conteneur
COPY app.py /app/app.py
# On lance la commande
CMD ["python", "/app/app.py"]