"""Tests qui exposent les limites intentionnelles de la version sans SOLID."""
import unittest
from ecommerce.checkout import Carte, Checkout, OperationsCommerce, Virement, StockageMemoire


class TestAntiPatterns(unittest.TestCase):
    def test_violation_lsp(self):
        self.assertIsInstance(Carte().payer(100), str)
        self.assertIsInstance(Virement().payer(100), dict)

    def test_violation_isp(self):
        self.assertIsInstance(Carte(), OperationsCommerce)
        with self.assertRaises(NotImplementedError):
            Carte().sauvegarder({})

    def test_couplage_dip(self):
        self.assertIsInstance(Checkout().stockage, StockageMemoire)
