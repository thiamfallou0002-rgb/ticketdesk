"""Tests unitaires du module de statistiques."""

import unittest

from app.stats import compter_par_statut


class TestCompterParStatut(unittest.TestCase):
    def test_liste_vide(self):
        self.assertEqual(compter_par_statut([]), {})

    def test_comptage(self):
        tickets = [
            {"statut": "ouvert"},
            {"statut": "ouvert"},
            {"statut": "ferme"},
        ]
        self.assertEqual(compter_par_statut(tickets), {"ouvert": 2, "ferme": 1})

    def test_ticket_sans_statut_ignore(self):
        tickets = [
            {"titre": "Ticket sans clé statut"},
            {"statut": None},
            {"statut": "ouvert"},
        ]
        self.assertEqual(compter_par_statut(tickets), {"ouvert": 1})


if __name__ == "__main__":
    unittest.main()
