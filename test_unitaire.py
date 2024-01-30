import unittest
import pytest
from app import app, connect_db,  allowed_file
import pymysql
from werkzeug.datastructures import FileStorage
import os

#Premier test sur la connection a la bdd
@pytest.fixture
def database_connection():
    connection = connect_db()
    yield connection
    connection.close()

def test_connect_db(database_connection):
    # Assurez-vous que la connexion est établie avec succès
    assert database_connection is not None
    assert isinstance(database_connection, pymysql.connections.Connection)

  


#2eme test pour la recupiration des produit de la bdd 
class TestProductRoutes(unittest.TestCase):

    def setUp(self):
        # Créez une instance de l'application Flask pour les tests
        self.app = app.test_client()

    def tearDown(self):
        # Code de nettoyage si nécessaire
        pass

    def test_get_all_products_route(self):
        #on utilise le client de test pour simuler une requête GET à la route
        response = self.app.get('/')

        #on Vérifie que la réponse a un code de statut HTTP 200 (OK)
        self.assertEqual(response.status_code, 200)

        #on Vérifie que le contenu de la réponse contient les produits attendus
        self.assertIn(b'10', response.data)
        self.assertIn(b'Biscuits BIMO', response.data)

        
#3eme test pour les detail d'un produit 
        
@pytest.fixture
def app_client():
    # Créez une instance de l'application Flask pour les tests
    app.config['TESTING'] = True
    client = app.test_client()
    yield client


 

def test_product_details_route(app_client):
    # Identifiant de produit fictif pour le test
    product_id = 1

    # Utilisez le client de test pour simuler une requête GET à la route avec l'ID du produit
    response = app_client.get(f'/product_details/{product_id}')

    # Vérifiez que la réponse a un code de statut HTTP 200 (OK)
    assert response.status_code == 200

    # Vérifiez que la réponse contient les détails du produit attendus
    expected_details = fetch_product_details_from_database(product_id)

    if expected_details is not None:
        assert expected_details.get('nom_prod', '').encode() in response.data
        assert expected_details.get('description', '').encode() in response.data
        assert expected_details.get('composant', '').encode() in response.data
        assert expected_details.get('pointpositif', '').encode() in response.data
        assert expected_details.get('pointnegatif', '').encode() in response.data
        assert expected_details.get('image', '').encode() in response.data
    else:
        assert "Produit non trouvé".encode('utf-8') in response.data  # Ajoutez le message que vous avez défini dans votre template



def fetch_product_details_from_database(product_id):
    # Fonction de test pour récupérer les détails du produit à partir de la base de données (simulée)
    # Vous pouvez remplacer cela par votre propre logique de récupération depuis la base de données
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT nom_prod, description, composant, pointpositif, pointnegatif, image FROM produit WHERE id_prod = %s", (product_id,))
    product_details = cursor.fetchone()
    conn.close()
    if product_details:
            return {
                'nom_prod': product_details[0],
                'description': product_details[1],
                'composant': product_details[2],
                'pointpositif': product_details[3],
                'pointnegatif': product_details[4],
                'image': product_details[5]
            }
    else:
            # Gérer le cas où le produit n'est pas trouvé dans la base de données
            return None
    


if __name__ == '__main__':
    pytest.main()
