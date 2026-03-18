from flask import Flask
from redis import Redis

app = Flask(__name__)
# "ma-base" est le nom du service dans le docker-compose.yml
cache = Redis(host='ma-base', port=6379)

@app.route('/')
def hello():
    # On incrémente le compteur dans Redis
    visites = cache.incr('compteur')
    return f"""
    <h1>Bravo !</h1>
    <p>Ton application Flask communique avec Redis via le réseau Docker.</p>
    <p>Nombre de visites : <b>{visites}</b></p>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)