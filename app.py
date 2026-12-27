"""Serveur de démonstration locale, sans dépendances externes."""
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from ecommerce.checkout import ARCHITECTURE, creer_checkout

CATALOGUE = [
    {"id": "clavier", "nom": "Clavier mécanique", "detail": "Accessoire informatique", "prix": 50},
    {"id": "souris", "nom": "Souris sans fil", "detail": "Accessoire informatique", "prix": 30},
    {"id": "casque", "nom": "Casque audio", "detail": "Audio", "prix": 80},
]
REMISES = {"aucune": "Aucune remise", "vip": "VIP · 20 %", "etudiant": "Étudiant · 10 %", "blackfriday": "Black Friday · 30 %"}
PAIEMENTS = {"carte": "Carte bancaire", "paypal": "PayPal", "virement": "Virement"}
PAGE = Path(__file__).parent / "web" / "index.html"


def valider(data):
    if not isinstance(data, dict):
        raise ValueError("Commande invalide")
    client = data.get("client")
    if not isinstance(client, str) or len(client) > 254 or not re.fullmatch(r"[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+", client):
        raise ValueError("Adresse e-mail invalide")
    if data.get("remise") not in REMISES or data.get("paiement") not in PAIEMENTS:
        raise ValueError("Options invalides")
    quantites = data.get("quantites")
    if not isinstance(quantites, dict) or set(quantites) - {a["id"] for a in CATALOGUE}:
        raise ValueError("Panier invalide")
    if any(type(q) is not int or not 0 <= q <= 99 for q in quantites.values()):
        raise ValueError("Quantités invalides")
    articles = [{"prix": a["prix"], "quantite": quantites[a["id"]]}
                for a in CATALOGUE if quantites.get(a["id"], 0)]
    if not articles:
        raise ValueError("Le panier est vide")
    return client, articles, data["remise"], data["paiement"]


def creer_serveur(host="127.0.0.1", port=8000):
    checkout = creer_checkout()

    class Handler(BaseHTTPRequestHandler):
        def envoyer(self, data, status=200, content_type="application/json; charset=utf-8"):
            body = json.dumps(data, ensure_ascii=False).encode() if isinstance(data, (dict, list)) else data
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/":
                self.envoyer(PAGE.read_bytes(), content_type="text/html; charset=utf-8")
            elif self.path == "/api/catalogue":
                self.envoyer({"architecture": ARCHITECTURE, "produits": CATALOGUE, "remises": REMISES, "paiements": PAIEMENTS})
            elif self.path == "/api/commandes":
                self.envoyer(checkout.historique())
            else:
                self.envoyer({"erreur": "Route inconnue"}, 404)

        def do_POST(self):
            if self.path != "/api/commandes":
                self.envoyer({"erreur": "Route inconnue"}, 404)
                return
            try:
                taille = int(self.headers.get("Content-Length", "0"))
                if not 0 < taille <= 8192:
                    raise ValueError("Requête invalide")
                data = json.loads(self.rfile.read(taille))
                args = valider(data)
            except (ValueError, TypeError, UnicodeError):
                self.envoyer({"erreur": "Vérifiez l'e-mail, les options et les quantités du panier."}, 400)
                return
            self.envoyer(checkout.traiter(*args), 201)

    return HTTPServer((host, port), Handler)


if __name__ == "__main__":
    with creer_serveur() as server:
        print("EcommerceSOLID : http://127.0.0.1:8000")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
