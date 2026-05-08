from flask import Flask, render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy
import os                               
from werkzeug.utils import secure_filename
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()


app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URI')
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'images')

db = SQLAlchemy(app)


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('customer', 'vendor', 'admin'), default='customer')
    shipping_address = db.Column(db.Text)

class Product(db.Model):
    __tablename__ = 'products'
    product_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    base_price = db.Column(db.Numeric(10, 2), nullable=False)
    sale_price = db.Column(db.Numeric(10, 2))
    sale_end = db.Column(db.DateTime)
    inventory = db.Column(db.Integer, default=0)
    category = db.Column(db.String(50))
    color = db.Column(db.String(50))
    size = db.Column(db.String(20))
    image_url = db.Column(db.String(255), default='default_product.jpg')
    vendor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) 
    title = db.Column(db.String(255), nullable=False)
    warranty_months = db.Column(db.Integer, nullable=True)
    vendor = db.relationship('User', foreign_keys=[vendor_id])


class Interaction(db.Model):
    __tablename__ = 'interactions'
    interaction_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=True)
    line_item_id = db.Column(db.Integer, nullable=True) 
    type = db.Column(db.Enum('review', 'complaint', 'order'), nullable=False)
    title = db.Column(db.String(255))
    rating = db.Column(db.Integer)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(255))
    demand = db.Column(db.Enum('return', 'refund', 'warranty'), nullable=True)
    status = db.Column(db.Enum('pending', 'rejected', 'confirmed', 'processing', 'complete'), default='pending')
    review_date = db.Column(db.DateTime, server_default=db.func.current_timestamp())
    user = db.relationship('User', backref='interactions')
    product = db.relationship('Product')

class Address(db.Model):
    __tablename__ = 'addresses'
    address_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_name = db.Column(db.String(100), nullable=False)
    contact_number = db.Column(db.String(20), nullable=False)
    address_line1 = db.Column(db.String(255), nullable=False)
    address_line2 = db.Column(db.String(255))
    city = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    zip_code = db.Column(db.String(20), nullable=False)
    address_type = db.Column(db.Enum('home', 'office'), default='home')
    is_default = db.Column(db.Boolean, default=False)
    user = db.relationship('User', backref='addresses')

class Cart(db.Model):
    __tablename__ = 'cart'
    cart_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    color = db.Column(db.String(50), nullable=True) 
    size = db.Column(db.String(50), nullable=True)
    product = db.relationship('Product')

class LineItem(db.Model):
    __tablename__ = 'line_items'
    line_item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)
    total_price = db.Column(db.Numeric(10, 2))
    quantity = db.Column(db.Integer, nullable=False, default=1)
    color = db.Column(db.String(50))
    size = db.Column(db.String(50))
    price_at_purchase = db.Column(db.Numeric(10, 2))
    status = db.Column(db.Enum('cart', 'pending', 'confirmed', 'handed to delivery partner', 'shipped', 'cancelled'), default='cart')
    order_date = db.Column(db.DateTime, server_default=db.func.current_timestamp())
    user = db.relationship('User')
    product = db.relationship('Product')

class Message(db.Model):
    __tablename__ = 'messages'
    chat_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    recipient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text)
    image_url = db.Column(db.String(255))
    sent_at = db.Column(db.DateTime, server_default=db.func.current_timestamp())
    sender = db.relationship('User', foreign_keys=[sender_id])
    recipient = db.relationship('User', foreign_keys=[recipient_id])

# MAIN PAGE
@app.route('/')
def main():
    search_query = request.args.get('search')
    category = request.args.get('category')
    color = request.args.get('color')
    size = request.args.get('size')
    availability = request.args.get('availability')


    all_products = Product.query.with_entities(Product.color).all()
    available_colors = set()
    for p in all_products:
        if p.color:
        
            for c in p.color.split(','):
                c_stripped = c.strip()
                if c_stripped:
                    available_colors.add(c_stripped)
    
    
    available_colors = sorted(list(available_colors))

    query = Product.query

    if search_query:
        query = query.filter(Product.title.contains(search_query) | Product.description.contains(search_query))
    
    if category:
        query = query.filter(Product.category == category)
        
    
    if color:
        query = query.filter(Product.color.contains(color))
        
    
    if size:
        query = query.filter(Product.size.contains(size))

    if availability == 'in_stock':
        query = query.filter(Product.inventory > 0)
    elif availability == 'out_of_stock':
        query = query.filter(Product.inventory <= 0)

    user_id = session.get('user_id')
    user = User.query.get(user_id) if user_id else None

    products = query.all()
    
    
    return render_template('main.html', 
                           products=products, 
                           user=user,
                           available_colors=available_colors)

# REVIEW PAGE
@app.route('/product/<int:pid>/reviews', methods=['GET', 'POST'])
def reviews(pid):
    product_obj = Product.query.get_or_404(pid)
    user_id = session.get('user_id') 
    
    if request.method == 'POST':
        
        if not user_id:
            return redirect(url_for('login'))
            
        new_review = Interaction(
            user_id=user_id,        
            product_id=pid,
            type='review',
            rating=request.form.get('rating'),
            description=request.form.get('description'),
            image_url='default_review.jpg',
            status='complete' 
        )
        db.session.add(new_review)
        db.session.commit()
        return redirect(url_for('reviews', pid=pid))

    product_reviews = Interaction.query.filter_by(product_id=pid, type='review').all()

    
    sort_by = request.args.get('sort', 'newest')
    
    
    query = Interaction.query.filter_by(product_id=pid, type='review')

    
    if sort_by == 'newest':
        query = query.order_by(Interaction.interaction_id.desc())
    elif sort_by == 'oldest':
        query = query.order_by(Interaction.interaction_id.asc())
    elif sort_by == 'highest':
        query = query.order_by(Interaction.rating.desc())
    elif sort_by == 'lowest':
        query = query.order_by(Interaction.rating.asc())

    product_reviews = query.all()
    
    return render_template('review.html', product=product_obj, reviews=product_reviews)

# --- DELETE REVIEW ---
@app.route('/delete-review/<int:review_id>', methods=['POST'])
def delete_review(review_id):
    user_id = session.get('user_id')
    review = Interaction.query.get_or_404(review_id)
    
    
    if review.user_id != user_id:
        return "Unauthorized", 403
        
    product_id = review.product_id
    db.session.delete(review)
    db.session.commit()
    
    
    return redirect(url_for('reviews', pid=product_id))

# --- EDIT REVIEW ---
@app.route('/edit-review/<int:review_id>', methods=['GET', 'POST'])
def edit_review(review_id):
    user_id = session.get('user_id')
    review = Interaction.query.get_or_404(review_id)
    
    
    if review.user_id != user_id:
        return "Unauthorized", 403
        
    if request.method == 'POST':
        review.rating = request.form.get('rating')
        review.description = request.form.get('description')
        db.session.commit()
        return redirect(url_for('reviews', pid=review.product_id))
        
    return render_template('edit_review.html', review=review)

#SIGNUP PAGE
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        
        new_user = User(
            first_name=request.form.get('first_name'),
            last_name=request.form.get('last_name'),
            email=request.form.get('email'),
            username=request.form.get('username'),
            password=request.form.get('password'), 
            role=request.form.get('role')
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return redirect(url_for('main'))
    
    return render_template('signup.html')


#ACCOUNT PAGE
@app.route('/account', methods=['GET', 'POST'])
def account():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('signup'))

    user = User.query.get(user_id)
    
    
    user_line_items = LineItem.query.filter_by(user_id=user_id).order_by(LineItem.order_date.desc()).all()
    user_addresses = Address.query.filter_by(user_id=user_id).all()
    user_tickets = Interaction.query.filter_by(user_id=user_id, type='complaint').all()

    if request.method == 'POST':
        user.first_name = request.form.get('first_name')
        user.last_name = request.form.get('last_name')
        user.email = request.form.get('email')
        db.session.commit()
        return redirect(url_for('account'))

    
    return render_template('account.html', 
                           user=user, 
                           line_items=user_line_items, 
                           user_addresses=user_addresses,
                           tickets=user_tickets)

# - ADDRESS
@app.route('/add_address', methods=['POST'])
def add_address():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('signup'))

    new_addr = Address(
        user_id=user_id,
        receiver_name=request.form.get('receiver_name'),
        contact_number=request.form.get('contact_number'),
        address_line1=request.form.get('address_line1'),
        address_line2=request.form.get('address_line2'),
        city=request.form.get('city'),
        state=request.form.get('state'),
        zip_code=request.form.get('zip_code'),
        address_type=request.form.get('address_type')
    )
    
    db.session.add(new_addr)
    db.session.commit()
    
    return redirect(url_for('account'))

@app.route('/delete_address/<int:address_id>', methods=['POST'])
def delete_address(address_id):
    user_id = session.get('user_id')
    address = Address.query.get_or_404(address_id)
    
   
    if address.user_id != user_id:
        return "Unauthorized", 403
        
    db.session.delete(address)
    db.session.commit()
    return redirect(url_for('account'))


@app.route('/edit_address/<int:address_id>', methods=['POST'])
def edit_address(address_id):
    user_id = session.get('user_id')
    address = Address.query.get_or_404(address_id)
    
    
    if address.user_id != user_id:
        return "Unauthorized", 403
        
    address.receiver_name = request.form.get('receiver_name')
    address.contact_number = request.form.get('contact_number')
    address.address_line1 = request.form.get('address_line1')
    address.address_line2 = request.form.get('address_line2')
    address.city = request.form.get('city')
    address.state = request.form.get('state')
    address.zip_code = request.form.get('zip_code')
    address.address_type = request.form.get('address_type')
    
    db.session.commit()
    return redirect(url_for('account'))

@app.route('/set_default_address/<int:address_id>', methods=['POST'])
def set_default_address(address_id):
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('login'))

    
    Address.query.filter_by(user_id=user_id).update({'is_default': False})
    
   
    chosen_address = Address.query.get_or_404(address_id)
    if chosen_address.user_id == user_id: 
        chosen_address.is_default = True
        db.session.commit()
        
    return redirect(url_for('account'))

# LOGIN PAGE
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
    
        login_id = request.form.get('login_id')
        password = request.form.get('password')
        
        user = User.query.filter(
            ((User.username == login_id) | (User.email == login_id)),
            User.password == password
        ).first()
        
        if user:
            session['user_id'] = user.id
            return redirect(url_for('main'))
        else:
            return render_template('login.html', error="Invalid email/username or password.")
            
    return render_template('login.html')

# - LOGOUT
@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('main'))


#CART PAGE
@app.route('/cart')
def cart():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('signup'))
    
    cart_items = Cart.query.filter_by(user_id=user_id).all()
    user_addresses = Address.query.filter_by(user_id=user_id).all()

    subtotal = 0
    total_discount = 0
    
    for item in cart_items:
        base = float(item.product.base_price)
        subtotal += base * item.quantity

        sale_active = item.product.sale_price and (not item.product.sale_end or datetime.now() < item.product.sale_end)
        
        if sale_active and item.product.sale_price < item.product.base_price:
                    savings = (base - float(item.product.sale_price)) * item.quantity
                    total_discount += savings

    tax = (subtotal - total_discount) * 0.06
    shipping = 10.00 if (subtotal - total_discount) < 100 else 0.00
    final_total = (subtotal - total_discount) + tax + shipping
    
    return render_template('cart.html', 
                           items=cart_items,
                           user_addresses=user_addresses, 
                           subtotal=subtotal, 
                           discount=total_discount, 
                           tax=tax, 
                           shipping=shipping, 
                           total=final_total)


@app.context_processor
def inject_cart_count():
    cart_count = 0
    if 'user_id' in session:
        
        cart_items = Cart.query.filter_by(user_id=session['user_id']).all()
        cart_count = sum(item.quantity for item in cart_items)
    return dict(cart_count=cart_count, now=datetime.now())

@app.route('/remove_from_cart/<int:cart_id>')
def remove_from_cart(cart_id):
    item = Cart.query.get(cart_id)
    if item:
        db.session.delete(item)
        db.session.commit()
    return redirect(url_for('cart'))


# --- UPDATE CART ITEM ---
@app.route('/update_cart/<int:cart_id>', methods=['POST'])
def update_cart(cart_id):
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('login'))
        
    item = Cart.query.get_or_404(cart_id)
    
    if item.user_id != user_id:
        return "Unauthorized", 403
        
    new_color = request.form.get('color')
    new_size = request.form.get('size')
    new_qty = request.form.get('quantity')
    
    if new_color:
        item.color = new_color
    if new_size:
        item.size = new_size
    if new_qty:
        item.quantity = int(new_qty)
        
    db.session.commit()
    return redirect(url_for('cart'))



@app.route('/add_to_cart/<int:pid>', methods=['POST'])
def add_to_cart(pid):
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('signup'))
    
    
    selected_color = request.form.get('color')
    selected_size = request.form.get('size')
    
    
    item = Cart.query.filter_by(user_id=user_id, product_id=pid, color=selected_color, size=selected_size).first()
    
    if item:
        item.quantity += 1
    else:
        new_item = Cart(user_id=user_id, product_id=pid, color=selected_color, size=selected_size)
        db.session.add(new_item)
    
    db.session.commit()
    return redirect(url_for('cart'))



@app.route('/checkout', methods=['POST'])
def checkout():
    user_id = session.get('user_id')
    cart_items = Cart.query.filter_by(user_id=user_id).all()
    
    for item in cart_items:
        
        sale_active = item.product.sale_price and (not item.product.sale_end or datetime.now() < item.product.sale_end)
        final_price = item.product.sale_price if sale_active else item.product.base_price
        
        new_line_item = LineItem(
            user_id=user_id,
            product_id=item.product_id,
            quantity=item.quantity,
            color=item.color, 
            size=item.size,
            price_at_purchase=final_price,
            total_price=float(final_price) * item.quantity,
            status='pending'
        )
        db.session.add(new_line_item)
        
        if item.product.inventory >= item.quantity:
            item.product.inventory -= item.quantity
        else:
            
            item.product.inventory = 0 
            
        db.session.delete(item)

    db.session.commit()
    return redirect(url_for('main'))


# VENDOR DASHBOARD
@app.route('/vendor/dashboard')
def vendor_dashboard():
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    
    if not user or user.role not in ['vendor', 'admin']:
        return "Access Denied", 403

    
    vendor_orders = LineItem.query.join(Product).filter(Product.vendor_id == user_id).order_by(LineItem.order_date.desc()).all()
    
    return render_template('vendor.html', orders=vendor_orders)

@app.route('/vendor/update_status/<int:item_id>', methods=['POST'])
def update_order_status(item_id):
    user_id = session.get('user_id')
    order_item = LineItem.query.get_or_404(item_id)
    
    if order_item.product.vendor_id != user_id:
        return "Unauthorized", 403

    new_status = request.form.get('status')
    
    if new_status in ['pending', 'confirmed', 'handed to delivery partner', 'shipped', 'cancelled']:
        order_item.status = new_status
        db.session.commit()
        
    return redirect(url_for('vendor_dashboard'))


# - MANAGING PRODUCTS
@app.route('/vendor/manage-products')
def manage_products():
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    if not user or user.role not in ['vendor', 'admin']:
        return "Access Denied", 403

    
    if user.role == 'admin':
        vendor_products = Product.query.all()
        all_vendors = User.query.filter_by(role='vendor').all()
    else:
        vendor_products = Product.query.filter_by(vendor_id=user_id).all()
        all_vendors = []

    return render_template('manage_products.html', products=vendor_products, user=user, all_vendors=all_vendors)

# --- CREATE PRODUCT ---
@app.route('/vendor/add-product', methods=['POST'])
def add_product():
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    
    
    s_price = request.form.get('sale_price')
    s_price = float(s_price) if s_price else None
    s_end = request.form.get('sale_end')
    s_end = s_end if s_end else None
    w_months = request.form.get('warranty_months')
    w_months = int(w_months) if w_months else None

    
    image_file = request.files.get('image_file')
    filename = 'default_product.jpg' 
    if image_file and image_file.filename != '':
        filename = secure_filename(image_file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image_file.save(filepath)

    
    assigned_vendor = request.form.get('vendor_id')
    final_vendor_id = assigned_vendor if (user.role == 'admin' and assigned_vendor) else user_id

    new_product = Product(
        title=request.form.get('title'),
        description=request.form.get('description'),
        base_price=request.form.get('base_price'),
        inventory=request.form.get('inventory'),
        category=request.form.get('category'),
        color=request.form.get('color'),
        size=request.form.get('size'),
        sale_price=s_price,
        sale_end=s_end,
        warranty_months=w_months,
        image_url=filename, 
        vendor_id=final_vendor_id 
    )
    db.session.add(new_product)
    db.session.commit()
    return redirect(url_for('manage_products'))

# --- EDIT PRODUCT PAGE ---
@app.route('/vendor/edit-product/<int:pid>')
def edit_product_page(pid):
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    product = Product.query.get_or_404(pid)

    
    if product.vendor_id != user_id and user.role != 'admin':
        return "Unauthorized", 403

    all_vendors = User.query.filter_by(role='vendor').all() if user.role == 'admin' else []
    return render_template('edit_product.html', product=product, user=user, all_vendors=all_vendors)

# --- UPDATE PRODUCT ---
@app.route('/vendor/update-product/<int:pid>', methods=['POST'])
def update_product(pid):
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    product = Product.query.get_or_404(pid)

    if product.vendor_id != user_id and user.role != 'admin':
        return "Unauthorized", 403

    
    assigned_vendor = request.form.get('vendor_id')
    if user.role == 'admin' and assigned_vendor:
        product.vendor_id = assigned_vendor

    s_price = request.form.get('sale_price')
    s_end = request.form.get('sale_end')
    w_months = request.form.get('warranty_months')

    image_file = request.files.get('image_file')
    if image_file and image_file.filename != '':
        filename = secure_filename(image_file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image_file.save(filepath)
        product.image_url = filename

    product.title = request.form.get('title')
    product.base_price = request.form.get('base_price')
    product.sale_price = float(s_price) if s_price else None
    product.sale_end = s_end if s_end else None
    product.inventory = request.form.get('inventory')
    product.category = request.form.get('category')
    product.color = request.form.get('color')
    product.size = request.form.get('size')
    product.warranty_months = int(w_months) if w_months else None
    product.description = request.form.get('description')

    db.session.commit()
    return redirect(url_for('manage_products'))

# --- DELETE PRODUCT ---
@app.route('/vendor/delete-product/<int:pid>', methods=['POST'])
def delete_product(pid):
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    product = Product.query.get_or_404(pid)
    
    if product.vendor_id != user_id and user.role != 'admin':
        return "Unauthorized", 403
        
    Cart.query.filter_by(product_id=pid).delete()
    Interaction.query.filter_by(product_id=pid).delete()
    line_items = LineItem.query.filter_by(product_id=pid).all()
    
    for item in line_items:
        Interaction.query.filter_by(line_item_id=item.line_item_id).delete()
        db.session.delete(item) 
    
    db.session.delete(product)
    db.session.commit()
    
    return redirect(url_for('manage_products'))


# RETURN/REFUND/Complaint
@app.route('/request-return/<int:item_id>', methods=['GET', 'POST'])
def request_return(item_id):
    user_id = session.get('user_id')
    if not user_id: return redirect(url_for('login'))
    
    order_item = LineItem.query.get_or_404(item_id)
    if order_item.user_id != user_id: return "Unauthorized", 403

    if request.method == 'POST':
        new_ticket = Interaction(
            user_id=user_id,
            product_id=order_item.product_id,
            line_item_id=order_item.line_item_id,
            type='complaint',
            title=request.form.get('title'), 
            demand=request.form.get('demand'),
            description=request.form.get('description'),
            status='pending'
        )
        db.session.add(new_ticket)
        db.session.commit()
        return redirect(url_for('account'))

    return render_template('return_request.html', item=order_item)


@app.route('/vendor/support')
def vendor_support():
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    if not user or user.role not in ['vendor', 'admin']:
        return "Access Denied", 403

    if user.role == 'admin':
        tickets = Interaction.query.filter_by(type='complaint').order_by(Interaction.interaction_id.desc()).all()
    else:
        tickets = Interaction.query.join(Product).filter(
            Product.vendor_id == user_id, 
            Interaction.type == 'complaint'
        ).order_by(Interaction.interaction_id.desc()).all()

    return render_template('vendor_support.html', tickets=tickets)


@app.route('/vendor/update-ticket/<int:ticket_id>', methods=['POST'])
def update_ticket(ticket_id):
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    ticket = Interaction.query.get_or_404(ticket_id)

    
    if ticket.product.vendor_id != user_id and user.role != 'admin':
        return "Unauthorized", 403

    new_status = request.form.get('status')
    if new_status in ['pending', 'processing', 'complete', 'rejected']:
        ticket.status = new_status
        db.session.commit()

    return redirect(url_for('vendor_support'))


# CHAT
@app.route('/chat')
@app.route('/chat/<int:other_id>')
def chat(other_id=None):
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('login'))

    all_users = User.query.all()
    other_user = User.query.get(other_id) if other_id else None
    
    
    messages = []
    if other_user:
        messages = Message.query.filter(
            ((Message.sender_id == user_id) & (Message.recipient_id == other_id)) |
            ((Message.sender_id == other_id) & (Message.recipient_id == user_id))
        ).order_by(Message.sent_at.asc()).all()

    
    sent_to = db.session.query(Message.recipient_id).filter_by(sender_id=user_id).distinct()
    received_from = db.session.query(Message.sender_id).filter_by(recipient_id=user_id).distinct()
    active_ids = {row[0] for row in sent_to}.union({row[0] for row in received_from})
    
    convs = []
    for aid in active_ids:
        u = User.query.get(aid)
        if u:
            convs.append({'other_id': u.id, 'other_name': u.username})

    return render_template('chat.html', all_users=all_users, other_user=other_user, messages=messages, convs=convs)


@app.route('/chat/send', methods=['POST'])
def send_message():
    user_id = session.get('user_id')
    recipient_id = request.form.get('receiver_id') 
    content = request.form.get('content')
    
    if content and recipient_id:
       
        new_msg = Message(sender_id=user_id, recipient_id=recipient_id, content=content)
        db.session.add(new_msg)
        db.session.commit()
        
    return redirect(url_for('chat', other_id=recipient_id))

# ORDER PAGE
@app.route('/orders')
def orders():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('login'))

    user = User.query.get(user_id)
    user_line_items = LineItem.query.filter_by(user_id=user_id).order_by(LineItem.order_date.desc()).all()
    user_tickets = Interaction.query.filter_by(user_id=user_id, type='complaint').all()

    return render_template('orders.html', 
                           user=user, 
                           line_items=user_line_items, 
                           tickets=user_tickets)


@app.route('/product/<int:pid>')
def view_product(pid):

    product_obj = Product.query.get_or_404(pid)
    
    user_id = session.get('user_id')
    user = User.query.get(user_id) if user_id else None
    
    return render_template('product.html', product=product_obj, user=user)
if __name__ == "__main__":
    app.run(debug=True)