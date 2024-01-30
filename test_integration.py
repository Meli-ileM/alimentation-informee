# Importez les bibliothèques nécessaires
import pytest
from flask import Flask, render_template
from app import app, connect_db

# Définissez une classe pour les tests d'intégration
class TestIntegration:

    # Testez l'interaction entre la route et la base de données
    def test_get_all_products_integration(self):
        # Utilisez le client de test pour simuler une requête GET à la route
        with app.test_client() as client:
            response = client.get('/')

            # Vérifiez que la réponse a un code de statut HTTP 200 (OK)
            assert response.status_code == 200

            # Vérifiez que le contenu de la réponse contient les balises HTML attendues
            assert b'<html lang="en">' in response.data
            assert b'<h1 class="heading">Liste des produits</h1>' in response.data

            # Vérifiez l'interaction avec la base de données (ici, la fonction connect_db)
            with app.app_context():
                conn = connect_db()
                assert conn is not None
