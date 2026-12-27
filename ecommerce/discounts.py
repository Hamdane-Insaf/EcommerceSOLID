from abc import ABC, abstractmethod


class Remise(ABC):
    @abstractmethod
    def appliquer(self, montant: float) -> float:
        """Retourne un montant compris entre zéro et le montant initial."""
        ...


class AucuneRemise(Remise):
    def appliquer(self, montant):
        return montant


class RemiseVIP(Remise):
    def appliquer(self, montant):
        return round(montant * 0.8, 2)


class RemiseEtudiant(Remise):
    def appliquer(self, montant):
        return round(montant * 0.9, 2)


class RemiseBlackFriday(Remise):
    def appliquer(self, montant):
        return round(montant * 0.7, 2)
