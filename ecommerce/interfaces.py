from typing import Protocol


class CommandeEcriture(Protocol):

    def sauvegarder(self, commande: dict) -> None:
        ...


class CommandeLecture(Protocol):

    def lister(self) -> list[dict]:
        ...


class Notifieur(Protocol):

    def notifier(
        self,
        destinataire: str,
        message: str
    ) -> None:
        ...