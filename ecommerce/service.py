from ecommerce.discounts import Remise
from ecommerce.interfaces import CommandeEcriture, Notifieur
from ecommerce.models import Commande
from ecommerce.payments import MoyenPaiement


class ServiceCommande:
    """Orchestre le cas d'utilisation ; ignore les implémentations concrètes."""

    def __init__(self, repo: CommandeEcriture, notifieur: Notifieur):
        self.repo = repo
        self.notifieur = notifieur

    def traiter(self, commande: Commande, remise: Remise, paiement: MoyenPaiement,
                nom_remise: str, nom_paiement: str) -> dict:
        sous_total = commande.sous_total()
        total = remise.appliquer(sous_total)
        confirmation = paiement.payer(total)
        resultat = {"client": commande.client, "sous_total": sous_total, "total": total,
                    "remise": nom_remise, "paiement": nom_paiement, "confirmation": confirmation}
        self.repo.sauvegarder(resultat)
        self.notifieur.notifier(commande.client, confirmation)
        return resultat
