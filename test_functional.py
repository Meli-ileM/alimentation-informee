# Importez les bibliothèques nécessaires
import pytest
from flask import Flask, render_template

# Importez la fonction à tester
from app import app

# Définissez une classe pour les tests fonctionnels
class TestFunctional:

    # Utilisez le décorateur pour indiquer que c'est un test
    @pytest.mark.parametrize("expected_data", [
        (b'10', b'Biscuits BIMO'),
        
    ])
    def test_get_all_products_route(self, expected_data):
        # Utilisez le client de test pour simuler une requête GET à la route
        with app.test_client() as client:
            response = client.get('/')

            # Vérifiez que la réponse a un code de statut HTTP 200 (OK)
            assert response.status_code == 200

            # Vérifiez que le contenu de la réponse contient les produits attendus
            for data in expected_data:
                assert data in response.data


