import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

app = Flask(__name__)
app.secret_key = "ecommerce_secure_lab_session_key"
DATABASE = "database.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        # Users Table (Role-based: 0 for regular customer, 1 for admin)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fullname TEXT NOT NULL,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role INTEGER DEFAULT 0
            );
        """)
        # Categories Table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            );
        """)
        # Products Table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                description TEXT,
                image_url TEXT,
                FOREIGN KEY (category_id) REFERENCES categories (id)
            );
        """)
        # Orders Table with user link
        conn.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                customer_name TEXT,
                payment_method TEXT,
                amount REAL,
                status TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            );
        """)

        cur = conn.cursor()
        # Seed default Admin and Demo User if empty
        cur.execute("SELECT COUNT(*) FROM users")
        if cur.fetchone()[0] == 0:
            admin_pwd = generate_password_hash("admin123")
            user_pwd = generate_password_hash("user123")
            conn.execute("INSERT INTO users (fullname, username, password_hash, role) VALUES (?, ?, ?, ?)",
                         ("Store Administrator", "admin", admin_pwd, 1))
            conn.execute("INSERT INTO users (fullname, username, password_hash, role) VALUES (?, ?, ?, ?)",
                         ("Demo Customer", "customer", user_pwd, 0))

        # Seed categories and products if empty
        cur.execute("SELECT COUNT(*) FROM categories")
        if cur.fetchone()[0] == 0:
            categories = [('Appetizers',), ('Main Course',), ('Desserts',), ('Beverages',)]
            conn.executemany("INSERT INTO categories (name) VALUES (?)", categories)

            products = [
                (1, 'Steamed Chicken Momo', 250.0, 'Traditional Nepali dumplings served with spicy tomato chutney.', 'momo.jpg'),
                (1, 'Crispy Spring Rolls', 200.0, 'Vegetable rolled appetizers served with sweet chili sauce.', 'spring_rolls.jpg'),
                (2, 'Chicken Biryani Special', 450.0, 'Aromatic basmati rice cooked with chicken and spices.', 'biryani.jpg'),
                (2, 'Paneer Butter Masala', 380.0, 'Cottage cheese cubes cooked in rich tomato and butter gravy.', 'paneer.jpg'),
                (3, 'Gulab Jamun with Rabdi', 150.0, 'Soft fried dough balls soaked in cardamom syrup.', 'gulab_jamun.jpg'),
                (4, 'Iced Himalayan Lemon Tea', 120.0, 'Chilled refreshing black tea with mountain mint.', 'lemon_tea.jpg')
            ]
            conn.executemany("INSERT INTO products (category_id, name, price, description, image_url) VALUES (?, ?, ?, ?, ?)", products)
        conn.commit()

# --- Access Control Decorators ---
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 1:
            flash("Unauthorized access: Administrative privileges required.", "danger")
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# --- Recommendation System Engine ---
def get_recommendations(cart_item_ids):
    with get_db() as conn:
        if not cart_item_ids:
            return conn.execute("SELECT * FROM products LIMIT 3").fetchall()
        placeholders = ",".join("?" for _ in cart_item_ids)
        current_cats = conn.execute(f"SELECT DISTINCT category_id FROM products WHERE id IN ({placeholders})", cart_item_ids).fetchall()
        cat_ids = [row['category_id'] for row in current_cats] if current_cats else [1]
        cat_placeholders = ",".join("?" for _ in cat_ids)

        query = f"""
            SELECT * FROM products 
            WHERE id NOT IN ({placeholders}) 
            ORDER BY category_id IN ({cat_placeholders}) DESC, id DESC 
            LIMIT 3
        """
        return conn.execute(query, cart_item_ids + cat_ids).fetchall()

# --- Customer Storefront Routes ---
@app.route('/')
def index():
    cat_id = request.args.get('category')
    search_q = request.args.get('q', '').strip()

    with get_db() as conn:
        categories = conn.execute("SELECT * FROM categories").fetchall()
        sql = "SELECT p.*, c.name as category_name FROM products p JOIN categories c ON p.category_id = c.id WHERE 1=1"
        params = []
        if cat_id:
            sql += " AND p.category_id = ?"
            params.append(cat_id)
        if search_q:
            sql += " AND (p.name LIKE ? OR p.description LIKE ?)"
            params.extend([f"%{search_q}%", f"%{search_q}%"])
        products = conn.execute(sql, params).fetchall()

    cart = session.get('cart', {})
    cart_ids = [int(pid) for pid in cart.keys()]
    recommendations = get_recommendations(cart_ids)

    seo = {
        "title": "Fresh Gourmet Hub | Online Food Catalog",
        "description": "Browse dishes, order online with dynamic cart and simulated checkout.",
        "keywords": "ecommerce, food delivery, shopping cart, restaurant"
    }
    return render_template('index.html', categories=categories, products=products,
                           recommendations=recommendations, seo=seo, active_cat=cat_id)

# --- Authentication (Register / Login / Logout) ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        username = request.form['username'].strip().lower()
        password = request.form['password']

        with get_db() as conn:
            existing = conn.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
            if existing:
                flash("Username already exists. Please choose another.", "danger")
                return redirect(url_for('register'))
            
            pwd_hash = generate_password_hash(password)
            conn.execute("INSERT INTO users (fullname, username, password_hash, role) VALUES (?, ?, ?, ?)",
                         (fullname, username, pwd_hash, 0))
            conn.commit()
            flash("Registration successful! You can now log in.", "success")
            return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip().lower()
        password = request.form['password']

        with get_db() as conn:
            user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

            if user and check_password_hash(user['password_hash'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['fullname'] = user['fullname']
                session['role'] = user['role']
                flash(f"Welcome back, {user['fullname']}!", "success")

                if user['role'] == 1:
                    return redirect(url_for('admin_dashboard'))
                return redirect(url_for('index'))
            else:
                flash("Invalid username or password.", "danger")

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("You have been signed out.", "info")
    return redirect(url_for('index'))

# --- Shopping Cart & Checkout ---
@app.route('/cart/add/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    cart = session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    session['cart'] = cart
    return redirect(request.referrer or url_for('index'))

@app.route('/cart')
def view_cart():
    cart = session.get('cart', {})
    items = []
    total = 0.0
    with get_db() as conn:
        for pid, qty in cart.items():
            prod = conn.execute("SELECT * FROM products WHERE id = ?", (int(pid),)).fetchone()
            if prod:
                subtotal = prod['price'] * qty
                total += subtotal
                items.append({'product': prod, 'qty': qty, 'subtotal': subtotal})

    cart_ids = [int(pid) for pid in cart.keys()]
    recommendations = get_recommendations(cart_ids)
    return render_template('cart.html', items=items, total=total, recommendations=recommendations)

@app.route('/cart/update', methods=['POST'])
def update_cart():
    product_id = request.form.get('product_id')
    action = request.form.get('action')
    cart = session.get('cart', {})

    if product_id in cart:
        if action == 'increase':
            cart[product_id] += 1
        elif action == 'decrease':
            cart[product_id] -= 1
            if cart[product_id] <= 0:
                del cart[product_id]
        elif action == 'remove':
            del cart[product_id]

    session['cart'] = cart
    return redirect(url_for('view_cart'))

@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart = session.get('cart', {})
    if not cart:
        return redirect(url_for('index'))

    total = 0.0
    with get_db() as conn:
        for pid, qty in cart.items():
            prod = conn.execute("SELECT price FROM products WHERE id = ?", (int(pid),)).fetchone()
            if prod:
                total += prod['price'] * qty

    if request.method == 'POST':
        gateway = request.form.get('gateway')
        user_id = session['user_id']
        customer_name = session['fullname']

        with get_db() as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO orders (user_id, customer_name, payment_method, amount, status)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, customer_name, gateway, total, 'COMPLETED'))
            order_id = cur.lastrowid
            conn.commit()

        session.pop('cart', None)
        return render_template('checkout.html', success=True, order_id=order_id, amount=total, gateway=gateway)

    return render_template('checkout.html', success=False, total=total)

# --- Admin Dashboard & Product CRUD ---
@app.route('/admin')
@admin_required
def admin_dashboard():
    with get_db() as conn:
        products = conn.execute("""
            SELECT p.*, c.name as category_name 
            FROM products p 
            JOIN categories c ON p.category_id = c.id
            ORDER BY p.id DESC
        """).fetchall()
        orders = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
        categories = conn.execute("SELECT * FROM categories").fetchall()
        total_revenue = conn.execute("SELECT SUM(amount) FROM orders WHERE status = 'COMPLETED'").fetchone()[0] or 0.0

    return render_template('admin.html', products=products, orders=orders, categories=categories, revenue=total_revenue)

@app.route('/admin/product/add', methods=['POST'])
@admin_required
def admin_add_product():
    name = request.form['name']
    category_id = request.form['category_id']
    price = float(request.form['price'])
    description = request.form['description']
    image_url = request.form.get('image_url', 'default.jpg')

    with get_db() as conn:
        conn.execute("""
            INSERT INTO products (category_id, name, price, description, image_url)
            VALUES (?, ?, ?, ?, ?)
        """, (category_id, name, price, description, image_url))
        conn.commit()
    flash("New dish successfully registered into database.", "success")
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/product/delete/<int:product_id>', methods=['POST'])
@admin_required
def admin_delete_product(product_id):
    with get_db() as conn:
        conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()
    flash("Product deleted from database.", "info")
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)