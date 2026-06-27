from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "your_secret_key"


# 🔹 HOME PAGE (index.html)
@app.route('/')
def home():
    return render_template('index.html')


# 🔹 PRODUCTS PAGE
@app.route('/products')
def products():
    return render_template('products.html')


# 🔹 ADD TO CART

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    name = request.form.get('name')
    price = int(request.form.get('price'))
    quantity = int(request.form.get('quantity'))

    # get existing cart
    cart = session.get('cart', [])

    # check if item already exists
    found = False
    for item in cart:
        if item['name'] == name:
            item['quantity'] += quantity
            found = True
            break

    # if not found, add new item
    if not found:
        cart.append({
            'name': name,
            'price': price,
            'quantity': quantity
        })

    # save back to session
    session['cart'] = cart

    # ⚠️ IMPORTANT: redirect back to products (NOT checkout)
    return redirect('/products')

# 🔹 VIEW CART
@app.route('/cart')
def cart():
    cart = session.get('cart', [])
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)
# 🔹 REMOVE ITEM
@app.route('/remove/<int:index>')
def remove(index):
    if "cart" in session:
        session["cart"].pop(index)
        session.modified = True
    return redirect('/cart')


# 🔹 CHECKOUT
@app.route('/checkout')
def checkout():
    cart_items = session.get("cart", [])
    total = sum(item['price'] * item['quantity'] for item in cart_items)

    return render_template('checkout.html',
                           cart_items=cart_items,
                           total=total)

# 🔹 CONTACT PAGE
@app.route('/contact')
def contact():
    return render_template('contact.html')


# 🔹 ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')
# 🔹 CHECKOUT PAGE (show items before placing order)
@app.route('/checkout_page')
def checkout_page():
    cart_items = session.get("cart", [])
    total = sum(item['price'] * item['quantity'] for item in cart_items)
    return render_template('checkout.html', cart_items=cart_items, total=total)

reviews_data = [
    {"name": "Riya", "message": "Amazing cake!", "rating": 5, "img": "avatar1.png"},
    {"name": "Arun", "message": "Milkshake was great!", "rating": 4, "img": "avatar2.png"},
    {"name": "Sneha", "message": "Loved the snacks!", "rating": 5, "img": "avatar3.png"},
    {"name": "Rahul", "message": "Good quality!", "rating": 4, "img": "avatar4.png"},
    {"name": "Kavya", "message": "Best bakery! and items should with low cost", "rating": 3.5, "img": "avatar5.png"}
]

@app.route("/reviews")
def reviews():
    return render_template("reviews.html", reviews=reviews_data)

@app.route("/add_review", methods=["POST"])
def add_review():
    name = request.form["name"]
    message = request.form["message"]
    rating = request.form["rating"]

    reviews_data.append({
        "name": name,
        "message": message,
        "rating": rating,
        "img": "avatar1.png"   # default avatar
    })

    return redirect("/reviews")

# 🔹 PLACE ORDER
from datetime import datetime
import random

@app.route('/place_order', methods=['POST'])
def place_order():

    payment_method = request.form.get('payment')
    customer_name = request.form.get('customer_name')
    phone = request.form.get('phone')
    address = request.form.get('address')   # ✅ NEW

    order_items = session.get("cart", [])
    total = sum(item['price'] * item['quantity'] for item in order_items)

    order_id = "ORD" + str(random.randint(1000, 9999))
    date_time = datetime.now().strftime("%d-%m-%Y %H:%M")

    session.pop("cart", None)

    return render_template('order_success.html',
                           items=order_items,
                           total=total,
                           payment=payment_method,
                           order_id=order_id,
                           customer_name=customer_name,
                           phone=phone,
                           address=address,   # ✅ NEW
                           date_time=date_time)
    #Run app

if __name__ == "__main__":
    app.run(debug=True)