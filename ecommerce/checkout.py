"""Version volontairement mal structurée, à comparer avec avec-solid."""

ARCHITECTURE = "Sans SOLID"


class OperationsCommerce:
    """Interface trop large : chaque prestataire hérite de méthodes inutiles."""

    def payer(self, montant) -> str:
        """Retourne une confirmation de paiement textuelle."""
        raise NotImplementedError

    def sauvegarder(self, commande):
        raise NotImplementedError

    def notifier(self, client, message):
        raise NotImplementedError


class Carte(OperationsCommerce):
    def payer(self, montant):
        return f"Paiement CB de {montant:.2f} €"


class PayPal(OperationsCommerce):
    def payer(self, montant):
        return f"Paiement PayPal de {montant:.2f} €"


class Virement(OperationsCommerce):
    def payer(self, montant):
        # LSP : ne respecte pas le contrat textuel des autres paiements.
        return {"confirmation": f"Paiement par virement de {montant:.2f} €"}


class StockageMemoire(OperationsCommerce):
    def __init__(self):
        self.commandes = []

    def sauvegarder(self, commande):
        self.commandes.append(commande)


class NotificationConsole(OperationsCommerce):
    def notifier(self, client, message):
        print(f"Notification envoyée à {client} : {message}")


class Checkout:
    def __init__(self):
        # DIP : dépendances concrètes créées au sein du service.
        self.stockage = StockageMemoire()
        self.notification = NotificationConsole()

    def traiter(self, client, articles, remise, paiement):
        # SRP : calcul, remise, paiement, stockage et notification ensemble.
        sous_total = round(sum(a["prix"] * a["quantite"] for a in articles), 2)

        # OCP : chaque nouvelle remise exige de modifier cette méthode.
        if remise == "vip":
            total = round(sous_total * 0.8, 2)
        elif remise == "etudiant":
            total = round(sous_total * 0.9, 2)
        elif remise == "blackfriday":
            total = round(sous_total * 0.7, 2)
        elif remise == "aucune":
            total = sous_total
        else:
            raise ValueError("Remise inconnue")

        if paiement == "carte":
            confirmation = Carte().payer(total)
        elif paiement == "paypal":
            confirmation = PayPal().payer(total)
        elif paiement == "virement":
            confirmation = Virement().payer(total)
            # Rustine nécessaire parce que Virement n'est pas substituable.
            confirmation = confirmation["confirmation"]
        else:
            raise ValueError("Paiement inconnu")

        commande = {"client": client, "sous_total": sous_total, "total": total,
                    "remise": remise, "paiement": paiement, "confirmation": confirmation}
        self.stockage.sauvegarder(commande)
        self.notification.notifier(client, confirmation)
        return commande.copy()

    def historique(self):
        return [commande.copy() for commande in self.stockage.commandes]


def creer_checkout():
    return Checkout()
