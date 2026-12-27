"""Contrats, substitution et extension sans modification du service métier."""
import unittest

from ecommerce.checkout import Checkout
from ecommerce.discounts import AucuneRemise, Remise, RemiseBlackFriday, RemiseEtudiant, RemiseVIP
from ecommerce.models import Commande
from ecommerce.payments import Carte, MoyenPaiement, PaiementRefuse, PayPal, Virement
from ecommerce.service import ServiceCommande


class FakeWriter:
    """ISP : n'a besoin que de sauvegarder, pas de lister."""
    def __init__(self):
        self.commandes = []

    def sauvegarder(self, commande):
        self.commandes.append(commande.copy())


class FakeReader:
    def lister(self):
        return []


class FakeNotifieur:
    def __init__(self):
        self.messages = []

    def notifier(self, destinataire, message):
        self.messages.append((destinataire, message))


class RemiseFidelite(Remise):
    def appliquer(self, montant):
        return round(montant * 0.85, 2)


class PaiementMobile(MoyenPaiement):
    def payer(self, montant):
        return f"Paiement mobile : {montant:.2f} €"


class PaiementEchec(MoyenPaiement):
    def payer(self, montant):
        raise PaiementRefuse("Paiement simulé refusé")


class TestArchitectureSOLID(unittest.TestCase):
    def setUp(self):
        self.repo = FakeWriter()
        self.notifieur = FakeNotifieur()
        self.service = ServiceCommande(self.repo, self.notifieur)
        self.commande = Commande("client@example.com", [{"prix": 100, "quantite": 1}])

    def test_srp_calcul_independant(self):
        self.assertEqual(self.commande.sous_total(), 100)

    def test_lsp_remises(self):
        for strategie, attendu in [(AucuneRemise(), 100), (RemiseVIP(), 80), (RemiseEtudiant(), 90), (RemiseBlackFriday(), 70)]:
            with self.subTest(strategie=type(strategie).__name__):
                self.assertEqual(strategie.appliquer(100), attendu)
                self.assertEqual(strategie.appliquer(0), 0)
                self.assertTrue(0 <= strategie.appliquer(33.33) <= 33.33)

    def test_lsp_paiements(self):
        for paiement in [Carte(), PayPal(), Virement()]:
            with self.subTest(paiement=type(paiement).__name__):
                confirmation = paiement.payer(100)
                self.assertIsInstance(confirmation, str)
                self.assertIn("100.00", confirmation)

    def test_isp_et_dip_injection_sans_interface_superflue(self):
        self.assertFalse(hasattr(self.repo, "lister"))
        self.assertFalse(hasattr(self.notifieur, "payer"))
        resultat = self.service.traiter(self.commande, RemiseVIP(), Carte(), "vip", "carte")
        self.assertEqual(resultat["total"], 80)
        self.assertEqual(self.repo.commandes, [resultat])
        self.assertEqual(self.notifieur.messages, [(self.commande.client, resultat["confirmation"])])

    def test_ocp_strategies_extensibles(self):
        checkout = Checkout(self.service, FakeReader(), {"fidelite": RemiseFidelite()},
                            {"mobile": PaiementMobile()})
        resultat = checkout.traiter(self.commande.client, self.commande.articles, "fidelite", "mobile")
        self.assertEqual(resultat["total"], 85)
        self.assertIn("mobile", resultat["confirmation"])

    def test_paiement_refuse_non_enregistre_et_non_notifie(self):
        with self.assertRaises(PaiementRefuse):
            self.service.traiter(self.commande, AucuneRemise(), PaiementEchec(), "aucune", "echec")
        self.assertEqual(self.repo.commandes, [])
        self.assertEqual(self.notifieur.messages, [])
