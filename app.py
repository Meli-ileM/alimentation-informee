from flask import Flask, render_template, request, redirect, flash, url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import pymysql
from werkzeug.utils import secure_filename
import os
from werkzeug.security import check_password_hash



app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
UPLOAD_FOLDER = 'uploads'


app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')



def connect_db():
    conn = pymysql.connect(host='localhost', user='root', port=3306, database='aql')
    return conn 

login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, user_id, username, email):
        self.id = user_id
        self.username = username
        self.email = email

    def get_id(self):
        return str(self.id)


def get_user_from_database(user_id):
    conn = connect_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)  # Utilisez un dictionnaire pour récupérer les données sous forme de dictionnaire
    cursor.execute("SELECT id_adm, nom_adm, email FROM admin WHERE id_adm = %s", (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data
# ...
@login_manager.user_loader
def load_user(user_id):
    # Remplacez par la logique de récupération de l'utilisateur depuis la base de données
    user_data = get_user_from_database(user_id)
    
    if not user_data:
        return None

    user = User(user_data['id_adm'], user_data['nom_adm'], user_data['email'])
    return user
# ...





def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/', methods=['GET'])
def get_all_products():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id_prod, nom_prod, description, composant, pointpositif, pointnegatif, image FROM produit")
    products = cursor.fetchall()
    conn.close()
    return render_template('products.html', products=products)


@app.route('/product_details/<int:product_id>', methods=['GET'])
def product_details(product_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id_prod, nom_prod, description, composant, pointpositif, pointnegatif, image FROM produit WHERE id_prod = %s", (product_id,))
    product_details = cursor.fetchone()
    conn.close()

    if product_details:
        return render_template('product_details.html', product=product_details)
    else:
        # Gérer le cas où le produit n'existe pas (redirection, message d'erreur, etc.)
        
        return render_template('product_not_found.html') # Créez un template pour gérer ce cas spécifique

@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        nom_prod = request.form.get('nom_prod')
        description = request.form.get('description')
        composant = request.form.get('composant')
        pointpositif = request.form.get('pointpositif')
        pointnegatif = request.form.get('pointnegatif')

        image_file = request.files['productImage']

        if image_file and allowed_file(image_file.filename):
            filename = secure_filename(image_file.filename)
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            image_file.save(image_path)
        else:
            flash('Erreur: Fichier non autorisé ou manquant', 'error')

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO produit (nom_prod, description, composant, pointpositif, pointnegatif, image) VALUES (%s, %s, %s, %s, %s, %s)",
            (nom_prod, description, composant, pointpositif, pointnegatif, filename)
        )
        conn.commit()

        conn.close()

        flash('Produit ajouté avec succès!', 'success')
        return redirect(url_for('get_all_products'))

    return render_template('Ajout_Pro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user_data = get_user_from_database_by_email(email)

        if user_data and check_password_hash(user_data['motdepass'], password):
            user = User(user_data['id_adm'], user_data['nom_adm'], user_data['email'])
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('indexadmin'))
        else:
            flash('Login failed. Check your email and password.', 'error')

    return render_template('login.html')

def get_user_from_database_by_email(email):
    conn = connect_db()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT id_adm, nom_adm, email, motdepass FROM admin WHERE email = %s", (email,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/indexadmin')
@login_required
def indexadmin():
    return render_template('indexadmin.html')


# ...

# Function to retrieve products based on search input
def retrieve_products(search_input):
    conn = connect_db()
    cursor = conn.cursor()
    query = "SELECT id_prod, nom_prod, description, composant, pointpositif, pointnegatif, image FROM produit WHERE nom_prod LIKE %s"
    cursor.execute(query, ('%' + search_input + '%'))
    products = cursor.fetchall()
    conn.close()
    return products

# Route for handling the search form
@app.route("/", methods=['GET', 'POST'])
def search():
    if request.method == "POST":
        search_input = request.form.get('search_input')
        if search_input is not None:
            matched_products = retrieve_products(search_input)
            return render_template("products.html", products=matched_products, search_input=search_input)
        
    return render_template("products.html")



@app.route('/indexuser')
def indexuser():
    return render_template('indexuser.html')


@app.route('/contuct')
def contuct():
    return render_template('contuct.html')

if __name__ == '__main__':
    app.run()

