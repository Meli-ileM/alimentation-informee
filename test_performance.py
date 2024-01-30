from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 2)  # Intervalle de temps entre les requêtes

    @task
    def get_all_products(self):
        self.client.get('/')

# Exécutez le test avec la commande : locust -f test_performance.py
