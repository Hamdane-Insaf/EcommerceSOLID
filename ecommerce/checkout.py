"""Façade et racine de composition : branche avec SOLID."""
from collections.abc import Mapping

from ecommerce.discounts import AucuneRemise, Remise, RemiseBlackFriday, RemiseEtudiant, RemiseVIP
from ecommerce.interfaces import CommandeLecture
from ecommerce.models import Commande
from ecommerce.notifications import ConsoleNotifieur
from ecommerce.payments import Carte, MoyenPaiement, PayPal, Virement
from ecommerce.repositories import InMemoryRepository
from ecommerce.service import ServiceCommande

ARCHITECTURE = "Avec SOLID"


class Checkout:
    """Adapte les choix de l'interface aux stratégies injectées."""

    def __init__(self, service: ServiceCommande, lecteur: CommandeLecture,
                 remises: Mapping[str, Remise], paiements: Mapping[str, MoyenPaiement]):
        self.service = service
        self.lecteur = lecteur
        self.remises = remises
        self.paiements = paiements

    def traiter(self, client, articles, remise, paiement):
        try:
            strategie_remise = self.remises[remise]
            strategie_paiement = self.paiements[paiement]
        except KeyError:
            raise ValueError("Remise ou paiement inconnu") from None
        return self.service.traiter(Commande(client, articles), strategie_remise,
                                    strategie_paiement, remise, paiement)

    def historique(self):
        return self.lecteur.lister()


def creer_checkout():
    # Seule la racine de composition connaît les concrétions.
    repo = InMemoryRepository()
    service = ServiceCommande(repo, ConsoleNotifieur())
    return Checkout(service, repo,
                    {"aucune": AucuneRemise(), "vip": RemiseVIP(), "etudiant": RemiseEtudiant(),
                     "blackfriday": RemiseBlackFriday()},
                    {"carte": Carte(), "paypal": PayPal(), "virement": Virement()})
