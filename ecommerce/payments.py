from abc import ABC, abstractmethod


class PaiementRefuse(Exception):
    pass


class MoyenPaiement(ABC):

    @abstractmethod
    def payer(self, montant):
        pass


class Carte(MoyenPaiement):

    def payer(self, montant):
        return f"Paiement CB de {montant:.2f} €"


class PayPal(MoyenPaiement):

    def payer(self, montant):
        return f"Paiement PayPal de {montant:.2f} €"


class Virement(MoyenPaiement):

    def payer(self, montant):
        return f"Paiement par virement de {montant:.2f} €"


from ecommerce.discounts import RemiseVIP, RemiseBlackFriday

montant = 100

print(RemiseVIP().appliquer(montant))
print(RemiseBlackFriday().appliquer(montant))