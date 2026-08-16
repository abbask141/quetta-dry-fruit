from flask import Flask, render_template, request, redirect, session, flash
from database import get_db_connection
from dotenv import load_dotenv
from decimal import Decimal
import os


# Load environment variables
load_dotenv()


app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")


# =========================================
# HOME PAGE
# =========================================

@app.route("/")
def home():

    connection = get_db_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            p.id,
            p.name,
            p.description,
            p.origin,
            p.price_per_kg,
            p.stock_quantity,
            p.image_url,
            c.name AS category
        FROM products p
        JOIN categories c
            ON p.category_id = c.id
        ORDER BY p.id DESC
        LIMIT 6
    """

    cursor.execute(query)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "index.html",
        products=products
    )


# =========================================
# PRODUCTS PAGE
# =========================================

@app.route("/products")
def products():

    connection = get_db_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            p.id,
            p.name,
            p.description,
            p.origin,
            p.price_per_kg,
            p.stock_quantity,
            p.image_url,
            c.name AS category
        FROM products p
        JOIN categories c
            ON p.category_id = c.id
        ORDER BY p.id DESC
    """

    cursor.execute(query)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "products.html",
        products=products
    )


# =========================================
# CART PAGE
# =========================================

@app.route("/cart")
def cart():

    cart = session.get("cart", [])

    total = 0

    for item in cart:

        total += item["price"] * item["quantity"]

    return render_template(
        "cart.html",
        cart=cart,
        total=total
    )


# =========================================
# ADD TO CART
# =========================================

@app.route("/add-to-cart", methods=["POST"])
def add_to_cart():

    product_id = request.form["product_id"]
    name = request.form["name"]
    weight = request.form["weight"]
    price = float(request.form["price"])
    image = request.form["image"]

    quantity = int(
        request.form.get("quantity", 1)
    )

    cart = session.get("cart", [])

    found = False

    for item in cart:

        if (
            item["product_id"] == product_id
            and item["weight"] == weight
        ):

            item["quantity"] += quantity

            found = True

            break


    if not found:

        cart.append({

            "product_id": product_id,

            "name": name,

            "weight": weight,

            "price": price,

            "image": image,

            "quantity": quantity

        })


    session["cart"] = cart

    session.modified = True


    flash(
        f"{name} ({weight}) added to your cart!",
        "success"
    )


    return redirect("/products")
# =========================================
# UPDATE CART QUANTITY
# =========================================

@app.route("/update-cart", methods=["POST"])
def update_cart():

    product_id = request.form["product_id"]
    weight = request.form["weight"]
    action = request.form["action"]

    cart = session.get("cart", [])


    for item in cart:

        if (
            item["product_id"] == product_id
            and item["weight"] == weight
        ):

            if action == "increase":

                item["quantity"] += 1


            elif action == "decrease":

                item["quantity"] -= 1


            # Remove item if quantity becomes zero

            if item["quantity"] <= 0:

                cart.remove(item)

            break


    session["cart"] = cart

    session.modified = True


    return redirect("/cart")


# =========================================
# REMOVE FROM CART
# =========================================

@app.route("/remove-from-cart", methods=["POST"])
def remove_from_cart():

    product_id = request.form["product_id"]
    weight = request.form["weight"]

    cart = session.get("cart", [])


    cart = [
        item
        for item in cart
        if not (
            item["product_id"] == product_id
            and item["weight"] == weight
        )
    ]


    session["cart"] = cart

    session.modified = True


    flash(
        "Item removed from your cart.",
        "success"
    )


    return redirect("/cart")
@app.route("/products/<int:product_id>")
def product_details(product_id):

    connection = get_db_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            p.id,
            p.name,
            p.description,
            p.origin,
            p.price_per_kg,
            p.stock_quantity,
            p.image_url,
            c.name AS category
        FROM products p
        JOIN categories c
            ON p.category_id = c.id
        WHERE p.id = %s
    """

    cursor.execute(query, (product_id,))

    product = cursor.fetchone()

    cursor.close()
    connection.close()

    if not product:
        return "Product not found", 404

    price_per_kg = product["price_per_kg"]

    prices = {
    "250g": price_per_kg * Decimal("0.25"),
    "500g": price_per_kg * Decimal("0.50"),
    "1kg": price_per_kg
   } 

    return render_template(
        "product_details.html",
        product=product,
        prices=prices
    )

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        message = request.form["message"].strip()

        if not name or not email or not message:

            flash(
                "Please fill in all required fields.",
                "error"
            )

            return redirect("/contact")

        connection = get_db_connection()

        cursor = connection.cursor()

        query = """
            INSERT INTO contacts
            (name, email, phone, message)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (name, email, phone, message)
        )

        connection.commit()

        cursor.close()
        connection.close()

        flash(
            "Thank you! Your inquiry has been sent successfully.",
            "success"
        )

        return redirect("/contact")

    return render_template("contact.html")

@app.route("/checkout", methods=["GET", "POST"])
def checkout():

    cart = session.get("cart", [])

    if not cart:
        flash("Your cart is empty.", "error")
        return redirect("/products")

    total = 0

    for item in cart:
        total += item["price"] * item["quantity"]

    if request.method == "POST":

        customer_name = request.form.get("customer_name", "").strip()
        customer_email = request.form.get("customer_email", "").strip()
        customer_phone = request.form.get("customer_phone", "").strip()
        customer_address = request.form.get("customer_address", "").strip()

        if not all([
            customer_name,
            customer_email,
            customer_phone,
            customer_address
        ]):

            flash(
                "Please fill in all required fields.",
                "error"
            )

            return render_template(
                "checkout.html",
                cart=cart,
                total=total
            )

        connection = get_db_connection()
        cursor = connection.cursor()

        try:

            # Create the main order
            order_query = """
                INSERT INTO orders
                (
                    customer_name,
                    customer_email,
                    customer_phone,
                    customer_address,
                    total_amount,
                    status
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            cursor.execute(
                order_query,
                (
                    customer_name,
                    customer_email,
                    customer_phone,
                    customer_address,
                    total,
                    "Pending"
                )
            )

            order_id = cursor.lastrowid


            # Add every cart item to order_items
            item_query = """
                INSERT INTO order_items
                (
                    order_id,
                    product_id,
                    weight_grams,
                    quantity,
                    price
                )
                VALUES (%s, %s, %s, %s, %s)
            """

            for item in cart:

                # Convert 250g / 500g / 1kg into grams
                weight_text = item["weight"]

                if weight_text == "250g":
                    weight_grams = 250

                elif weight_text == "500g":
                    weight_grams = 500

                elif weight_text == "1kg":
                    weight_grams = 1000

                else:
                    weight_grams = 500


                cursor.execute(
                    item_query,
                    (
                        order_id,
                        int(item["product_id"]),
                        weight_grams,
                        item["quantity"],
                        item["price"]
                    )
                )


            connection.commit()

            # Empty the cart after successful order
            session.pop("cart", None)

            return render_template(
                "order_success.html",
                order_id=order_id,
                customer_name=customer_name,
                total=total
            )


        except Exception as e:

            connection.rollback()

            print("ORDER ERROR:", e)

            flash(
                "Something went wrong while placing your order.",
                "error"
            )

            return render_template(
                "checkout.html",
                cart=cart,
                total=total
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "checkout.html",
        cart=cart,
        total=total
    )
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT id, username
            FROM admin
            WHERE username = %s
            AND password = %s
        """

        cursor.execute(
            query,
            (username, password)
        )

        admin = cursor.fetchone()

        cursor.close()
        connection.close()

        if admin:

            session["admin_id"] = admin["id"]
            session["admin_username"] = admin["username"]

            return redirect("/admin/dashboard")

        flash(
            "Invalid username or password.",
            "error"
        )

    return render_template("admin_login.html")
@app.route("/admin/dashboard")
def admin_dashboard():

    # Make sure admin is logged in
    if "admin_id" not in session:
        return redirect("/admin/login")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)


    # =========================================
    # ORDER STATISTICS
    # =========================================

    cursor.execute("""
        SELECT
            COUNT(*) AS total_orders,

            COALESCE(
                SUM(
                    CASE
                        WHEN status = 'Completed'
                        THEN total_amount
                        ELSE 0
                    END
                ),
                0
            ) AS total_revenue,

            SUM(
                CASE
                    WHEN status = 'Pending'
                    THEN 1
                    ELSE 0
                END
            ) AS pending_orders,

            SUM(
                CASE
                    WHEN status = 'Completed'
                    THEN 1
                    ELSE 0
                END
            ) AS completed_orders,

            SUM(
                CASE
                    WHEN status = 'Cancelled'
                    THEN 1
                    ELSE 0
                END
            ) AS cancelled_orders

        FROM orders
    """)

    order_stats = cursor.fetchone()


    # =========================================
    # TOTAL PRODUCTS
    # =========================================

    cursor.execute("""
        SELECT COUNT(*) AS total_products
        FROM products
    """)

    total_products = cursor.fetchone()["total_products"]


    # =========================================
    # LOW STOCK PRODUCTS
    # =========================================

    cursor.execute("""
        SELECT COUNT(*) AS low_stock
        FROM products
        WHERE stock_quantity <= 5
    """)

    low_stock = cursor.fetchone()["low_stock"]


    # =========================================
    # RECENT ORDERS
    # =========================================

    cursor.execute("""
        SELECT
            id,
            customer_name,
            customer_phone,
            total_amount,
            status,
            created_at
        FROM orders
        ORDER BY created_at DESC
        LIMIT 10
    """)

    recent_orders = cursor.fetchall()


    # =========================================
    # PRODUCTS
    # =========================================

    cursor.execute("""
        SELECT
            p.id,
            p.name,
            c.name AS category,
            p.price_per_kg,
            p.stock_quantity,
            p.image_url
        FROM products p
        JOIN categories c
            ON p.category_id = c.id
        ORDER BY p.id DESC
    """)

    products = cursor.fetchall()


    # =========================================
    # CLOSE DATABASE
    # =========================================

    cursor.close()
    connection.close()


    # =========================================
    # SEND DATA TO DASHBOARD
    # =========================================

    return render_template(
        "admin_dashboard.html",

        total_revenue=order_stats["total_revenue"] or 0,

        total_orders=order_stats["total_orders"] or 0,

        pending_orders=order_stats["pending_orders"] or 0,

        completed_orders=order_stats["completed_orders"] or 0,

        cancelled_orders=order_stats["cancelled_orders"] or 0,

        total_products=total_products,

        low_stock=low_stock,

        recent_orders=recent_orders,

        products=products
    )
@app.route("/admin/logout")
def admin_logout():

    session.pop("admin_id", None)
    session.pop("admin_username", None)

    flash("You have been logged out.", "success")

    return redirect("/admin/login")
@app.route("/admin/products/add", methods=["GET", "POST"])
def add_product():

    if "admin_id" not in session:
        return redirect("/admin/login")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Get categories for the form
    cursor.execute("""
        SELECT id, name
        FROM categories
        ORDER BY name
    """)

    categories = cursor.fetchall()

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        category_id = request.form.get("category_id")
        description = request.form.get("description", "").strip()
        origin = request.form.get("origin", "").strip()
        price_per_kg = request.form.get("price_per_kg")
        stock_quantity = request.form.get("stock_quantity")
        image_url = request.form.get("image_url", "").strip()
        nutritional_info = request.form.get("nutritional_info", "").strip()
        storage_info = request.form.get("storage_info", "").strip()
        shelf_life = request.form.get("shelf_life", "").strip()

        # Basic validation
        if not name or not category_id or not price_per_kg or not stock_quantity:
            flash("Please fill in all required fields.", "error")

            cursor.close()
            connection.close()

            return render_template(
                "admin_add_product.html",
                categories=categories
            )

        try:

            price_per_kg = float(price_per_kg)
            stock_quantity = float(stock_quantity)

            if price_per_kg < 0 or stock_quantity < 0:
                raise ValueError

            query = """
                INSERT INTO products
                (
                    name,
                    category_id,
                    description,
                    origin,
                    price_per_kg,
                    stock_quantity,
                    image_url,
                    nutritional_info,
                    storage_info,
                    shelf_life
                )
                VALUES
                (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
            """

            cursor.execute(
                query,
                (
                    name,
                    category_id,
                    description,
                    origin,
                    price_per_kg,
                    stock_quantity,
                    image_url,
                    nutritional_info,
                    storage_info,
                    shelf_life
                )
            )

            connection.commit()

            flash(
                f"{name} was added successfully!",
                "success"
            )

            cursor.close()
            connection.close()

            return redirect("/admin/dashboard")

        except ValueError:

            flash(
                "Price and stock must be valid positive numbers.",
                "error"
            )

    cursor.close()
    connection.close()

    return render_template(
        "admin_add_product.html",
        categories=categories
    )
@app.route("/admin/products/edit/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):

    if "admin_id" not in session:
        return redirect("/admin/login")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Get categories
    cursor.execute("""
        SELECT id, name
        FROM categories
        ORDER BY name
    """)

    categories = cursor.fetchall()

    # Get product
    cursor.execute("""
        SELECT *
        FROM products
        WHERE id = %s
    """, (product_id,))

    product = cursor.fetchone()

    if not product:

        cursor.close()
        connection.close()

        flash("Product not found.", "error")

        return redirect("/admin/dashboard")

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        category_id = request.form.get("category_id")
        description = request.form.get("description", "").strip()
        origin = request.form.get("origin", "").strip()
        price_per_kg = request.form.get("price_per_kg")
        stock_quantity = request.form.get("stock_quantity")
        image_url = request.form.get("image_url", "").strip()
        nutritional_info = request.form.get(
            "nutritional_info", ""
        ).strip()
        storage_info = request.form.get(
            "storage_info", ""
        ).strip()
        shelf_life = request.form.get(
            "shelf_life", ""
        ).strip()

        if not name or not category_id or not price_per_kg or not stock_quantity:

            flash(
                "Please fill in all required fields.",
                "error"
            )

            cursor.close()
            connection.close()

            return render_template(
                "admin_edit_product.html",
                product=product,
                categories=categories
            )

        try:

            price_per_kg = float(price_per_kg)
            stock_quantity = float(stock_quantity)

            if price_per_kg < 0 or stock_quantity < 0:
                raise ValueError

            query = """
                UPDATE products
                SET
                    name = %s,
                    category_id = %s,
                    description = %s,
                    origin = %s,
                    price_per_kg = %s,
                    stock_quantity = %s,
                    image_url = %s,
                    nutritional_info = %s,
                    storage_info = %s,
                    shelf_life = %s
                WHERE id = %s
            """

            cursor.execute(
                query,
                (
                    name,
                    category_id,
                    description,
                    origin,
                    price_per_kg,
                    stock_quantity,
                    image_url,
                    nutritional_info,
                    storage_info,
                    shelf_life,
                    product_id
                )
            )

            connection.commit()

            flash(
                f"{name} was updated successfully!",
                "success"
            )

            cursor.close()
            connection.close()

            return redirect("/admin/dashboard")

        except ValueError:

            flash(
                "Price and stock must be valid positive numbers.",
                "error"
            )

    cursor.close()
    connection.close()

    return render_template(
        "admin_edit_product.html",
        product=product,
        categories=categories
    )
@app.route("/admin/products/delete/<int:product_id>", methods=["POST"])
def delete_product(product_id):

    if "admin_id" not in session:
        return redirect("/admin/login")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Check if product exists
    cursor.execute(
        "SELECT name FROM products WHERE id = %s",
        (product_id,)
    )

    product = cursor.fetchone()

    if not product:

        cursor.close()
        connection.close()

        flash("Product not found.", "error")

        return redirect("/admin/dashboard")

    try:

        # Delete product
        cursor.execute(
            "DELETE FROM products WHERE id = %s",
            (product_id,)
        )

        connection.commit()

        flash(
            f"{product['name']} was deleted successfully.",
            "success"
        )

    except Exception as e:

        connection.rollback()

        flash(
            "Unable to delete this product. It may be connected to an existing order.",
            "error"
        )

    finally:

        cursor.close()
        connection.close()

    return redirect("/admin/dashboard")
@app.route("/admin/orders/<int:order_id>")
def admin_order_details(order_id):

    if "admin_id" not in session:
        return redirect("/admin/login")

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Get order information
    cursor.execute("""
        SELECT
            id,
            customer_name,
            customer_email,
            customer_phone,
            customer_address,
            total_amount,
            status,
            created_at
        FROM orders
        WHERE id = %s
    """, (order_id,))

    order = cursor.fetchone()

    if not order:

        cursor.close()
        connection.close()

        flash("Order not found.", "error")

        return redirect("/admin/dashboard")

    # Get products in this order
    cursor.execute("""
        SELECT
            oi.id,
            oi.product_id,
            oi.weight_grams,
            oi.quantity,
            oi.price,
            p.name,
            p.image_url
        FROM order_items oi
        JOIN products p
            ON oi.product_id = p.id
        WHERE oi.order_id = %s
    """, (order_id,))

    items = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "admin_order_details.html",
        order=order,
        items=items
    )
@app.route(
    "/admin/orders/<int:order_id>/status",
    methods=["POST"]
)
def update_order_status(order_id):

    # Make sure admin is logged in
    if "admin_id" not in session:
        return redirect("/admin/login")


    # Get selected status
    status = request.form.get("status")


    # Allowed statuses
    allowed_statuses = [
        "Pending",
        "Completed",
        "Cancelled"
    ]


    # Validate status
    if status not in allowed_statuses:

        flash(
            "Invalid order status.",
            "error"
        )

        return redirect("/admin/dashboard")


    connection = get_db_connection()
    cursor = connection.cursor()


    try:

        # Check whether the order exists
        cursor.execute(
            """
            SELECT id
            FROM orders
            WHERE id = %s
            """,
            (order_id,)
        )

        order = cursor.fetchone()


        if not order:

            flash(
                f"Order #{order_id} was not found.",
                "error"
            )

            return redirect("/admin/dashboard")


        # Update order status
        cursor.execute(
            """
            UPDATE orders
            SET status = %s
            WHERE id = %s
            """,
            (status, order_id)
        )


        connection.commit()


        flash(
            f"Order #{order_id} status updated to {status}.",
            "success"
        )


    except Exception as e:

        connection.rollback()

        print(
            "ORDER STATUS UPDATE ERROR:",
            e
        )

        flash(
            "Something went wrong while updating the order status.",
            "error"
        )


    finally:

        cursor.close()
        connection.close()


    # Return to admin dashboard
    return redirect("/admin/dashboard")
# View Order Route

@app.route("/order/<int:order_id>")
def order_details(order_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Get order information
    cursor.execute("""
        SELECT
            id,
            customer_name,
            customer_email,
            customer_phone,
            customer_address,
            total_amount,
            status,
            created_at
        FROM orders
        WHERE id = %s
    """, (order_id,))

    order = cursor.fetchone()

    if not order:
        cursor.close()
        connection.close()
        return "Order not found", 404


    # Get products belonging to this order
    cursor.execute("""
        SELECT
            oi.product_id,
            oi.weight_grams,
            oi.quantity,
            oi.price,
            p.name,
            p.image_url
        FROM order_items oi
        JOIN products p
            ON oi.product_id = p.id
        WHERE oi.order_id = %s
    """, (order_id,))

    items = cursor.fetchall()

    cursor.close()
    connection.close()


    return render_template(
        "order_details.html",
        order=order,
        items=items
    )


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":

    app.run(debug=True)
    
