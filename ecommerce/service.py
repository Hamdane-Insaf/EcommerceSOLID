class ServiceCommande:

    def __init__(self, repo, paiement, notifieur):
        self.repo = repo
        self.paiement = paiement
        self.notifieur = notifieur

    def traiter(self, commande, remise):

        total = commande.sous_total()

        total = remise.appliquer(total)

        confirmation = self.paiement.payer(total)

        self.repo.sauvegarder({
            "client": commande.client,
            "total": total
        })

        self.notifieur.notifier(
            commande.client,
            confirmation
        )

        return total