<div align="center">

# 🥗 Alimentation Informée

**A web app to check what's really inside food products: ingredients, strengths and weaknesses**
*Application web pour savoir ce que contiennent vraiment les produits alimentaires : composition, points positifs et négatifs*

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat&logo=mysql&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat&logo=pytest&logoColor=white)
![Locust](https://img.shields.io/badge/Locust-2E8B57?style=flat&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)

🇬🇧 [English](#-english) · 🇫🇷 [Français](#-français)

</div>

---

## 🇬🇧 English

### 💡 About
Alimentation Informée lets consumers look up food products and read, for each one, its ingredients plus its nutritional strengths and weaknesses (sugar, fat, salt, fibre…). An admin space lets the team add new products with a photo.
🎓 University project (2023), Quality Assurance course (AQL): the app was built together with a full test suite.

### ✨ Features
- 📋 Product list and product detail page (ingredients, strengths, weaknesses, photo)
- 🔎 Product search by name
- 🔐 Admin login (Flask-Login, hashed passwords)
- ➕ Add a product with image upload (allowed extensions checked, `secure_filename`)
- ✉️ Contact page

### 🧪 Tests
| File | Type | What it checks |
|---|---|---|
| `test_unitaire.py` | Unit | DB connection, product list route, product detail route |
| `test_functional.py` | Functional | Expected products shown on the home page |
| `test_integration.py` | Integration | Route ↔ database interaction and rendered HTML |
| `test_performance.py` | Load | Home page under load with Locust |

### 🚀 Getting started
```bash
pip install -r requirements.txt
# Create the MySQL database "aql" and import the dump
mysql -u root -e "CREATE DATABASE aql"
mysql -u root aql < aql.sql
python app.py          # http://127.0.0.1:5000
pytest                 # unit, functional and integration tests
locust -f test_performance.py   # load test
```
Demo admin account: `admin@example.com` / `admin123`.

---

## 🇫🇷 Français

### 💡 À propos
Alimentation Informée permet de consulter des produits alimentaires et de voir, pour chacun, sa composition ainsi que ses points positifs et négatifs sur le plan nutritionnel (sucres, matières grasses, sel, fibres…). Un espace administrateur permet d'ajouter de nouveaux produits avec leur photo.
🎓 Projet universitaire (2023), module d'Assurance Qualité Logicielle (AQL) : l'application a été développée avec une suite de tests complète.

### ✨ Fonctionnalités
- 📋 Liste des produits et fiche détaillée (composition, points positifs et négatifs, photo)
- 🔎 Recherche de produits par nom
- 🔐 Connexion administrateur (Flask-Login, mots de passe hachés)
- ➕ Ajout de produit avec envoi d'image (extensions contrôlées, `secure_filename`)
- ✉️ Page de contact

### 🧪 Tests
| Fichier | Type | Ce qui est vérifié |
|---|---|---|
| `test_unitaire.py` | Unitaire | Connexion à la base, route de la liste, route du détail produit |
| `test_functional.py` | Fonctionnel | Produits attendus sur la page d'accueil |
| `test_integration.py` | Intégration | Interaction route ↔ base de données et HTML rendu |
| `test_performance.py` | Charge | Page d'accueil sous charge avec Locust |

### 🚀 Lancer le projet
```bash
pip install -r requirements.txt
# Créer la base MySQL « aql » et importer le dump
mysql -u root -e "CREATE DATABASE aql"
mysql -u root aql < aql.sql
python app.py          # http://127.0.0.1:5000
pytest                 # tests unitaires, fonctionnels et d'intégration
locust -f test_performance.py   # test de charge
```
Compte administrateur de démo : `admin@example.com` / `admin123`.

---

<div align="center">

👩‍💻 [Meli-ileM](https://github.com/Meli-ileM)

</div>
