from abc import ABC, abstractmethod


class PaiementRefuse(Exception):
    pass


class MoyenPaiement(ABC):
    @abstractmethod
    def payer(self, montant: float) -> str:
        """Retourne une confirmation textuelle ou lève PaiementRefuse."""
        ...


class Carte(MoyenPaiement):
    def payer(self, montant):
        return f"Paiement CB de {montant:.2f} €"


class PayPal(MoyenPaiement):
    def payer(self, montant):
        return f"Paiement PayPal de {montant:.2f} €"


class Virement(MoyenPaiement):
    def payer(self, montant):
        # LSP : le même contrat que Carte et PayPal, aucune rustine cliente.
        return f"Paiement par virement de {montant:.2f} €"
