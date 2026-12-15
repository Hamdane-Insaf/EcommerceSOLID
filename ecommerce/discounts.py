from abc import ABC, abstractmethod


class Remise(ABC):

    @abstractmethod
    def appliquer(self, montant):
        pass


class AucuneRemise(Remise):

    def appliquer(self, montant):
        return montant


class RemiseVIP(Remise):

    def appliquer(self, montant):
        return montant * 0.8


class RemiseEtudiant(Remise):

    def appliquer(self, montant):
        return montant * 0.9


class RemiseBlackFriday(Remise):

    def appliquer(self, montant):
        return montant * 0.7