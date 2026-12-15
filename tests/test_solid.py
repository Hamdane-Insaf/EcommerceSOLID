import pytest

from ecommerce.discounts import (
    AucuneRemise,
    RemiseVIP,
    RemiseEtudiant
)


@pytest.mark.parametrize(
    "remise",
    [
        AucuneRemise(),
        RemiseVIP(),
        RemiseEtudiant()
    ]
)
def test_remise_respecte_le_contrat(remise):

    resultat = remise.appliquer(100)

    assert 0 <= resultat <= 100