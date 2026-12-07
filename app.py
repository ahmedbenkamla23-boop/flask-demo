from flask import Flask

app = Flask(__name__)


@app.get("/")
def accueil():
    return "<h1>Bonjour depuis Flask</h1><p>Déployé par ma PaaS privée.</p>"
