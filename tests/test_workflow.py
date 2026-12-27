"""Tests fonctionnels identiques dans les deux branches."""
import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from app import creer_serveur
from ecommerce.checkout import creer_checkout

ARTICLES = [{"prix": 50, "quantite": 2}, {"prix": 30, "quantite": 1}]


class TestCheckout(unittest.TestCase):
    def test_toutes_les_combinaisons(self):
        checkout = creer_checkout()
        for remise, total in {"aucune": 130, "vip": 104, "etudiant": 117, "blackfriday": 91}.items():
            for paiement in ("carte", "paypal", "virement"):
                with self.subTest(remise=remise, paiement=paiement):
                    result = checkout.traiter("client@example.com", ARTICLES, remise, paiement)
                    self.assertEqual(result["sous_total"], 130)
                    self.assertEqual(result["total"], total)
                    self.assertIsInstance(result["confirmation"], str)
                    self.assertEqual(result, checkout.historique()[-1])
        self.assertEqual(len(checkout.historique()), 12)

    def test_options_invalides(self):
        checkout = creer_checkout()
        for remise, paiement in [("inconnue", "carte"), ("vip", "inconnu")]:
            with self.assertRaises(ValueError):
                checkout.traiter("client@example.com", ARTICLES, remise, paiement)
        self.assertEqual(checkout.historique(), [])

    def test_historique_protege(self):
        checkout = creer_checkout()
        commande = checkout.traiter("client@example.com", ARTICLES, "vip", "carte")
        commande["total"] = 0
        checkout.historique()[0]["total"] = 1
        self.assertEqual(checkout.historique()[0]["total"], 104)


class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = creer_serveur(port=0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def get(self, path):
        with urlopen(self.url + path, timeout=5) as res:
            return json.load(res)

    def post(self, data):
        req = Request(self.url + "/api/commandes", data=json.dumps(data).encode(),
                      headers={"Content-Type": "application/json"}, method="POST")
        with urlopen(req, timeout=5) as res:
            self.assertEqual(res.status, 201)
            return json.load(res)

    def test_interface_et_catalogue(self):
        with urlopen(self.url + "/", timeout=5) as res:
            self.assertIn("Nouvelle commande", res.read().decode())
        self.assertEqual(len(self.get("/api/catalogue")["produits"]), 3)

    def test_commande_api(self):
        avant = len(self.get("/api/commandes"))
        result = self.post({"client": "client@example.com", "quantites": {"clavier": 2, "souris": 1},
                            "remise": "vip", "paiement": "virement"})
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(self.get("/api/commandes")), avant + 1)

    def test_requetes_invalides(self):
        avant = len(self.get("/api/commandes"))
        base = {"client": "client@example.com", "quantites": {"clavier": 2}, "remise": "vip", "paiement": "carte"}
        for changements in ({"quantites": {}}, {"quantites": {"clavier": -1}}, {"quantites": {"clavier": 1.5}},
                           {"quantites": {"intrus": 2}}, {"client": "invalide"}, {"paiement": []}):
            with self.subTest(changements=changements), self.assertRaises(HTTPError) as cm:
                self.post({**base, **changements})
            self.assertEqual(cm.exception.code, 400)
            cm.exception.close()
        self.assertEqual(len(self.get("/api/commandes")), avant)
