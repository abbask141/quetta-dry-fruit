# 🌰 Quetta Dry Fruit

> A full-stack e-commerce web application built with **Flask, MySQL, HTML, CSS, and Jinja2**, designed to provide an online shopping experience for premium dry fruits from Quetta, Pakistan.

---
🌐 Live Demo

[Visit Quetta Dry Fruit](https://quetta-dry-fruit-production.up.railway.app/)

The project is deployed and running on Railway.

## 📸 Preview

### Home Page

![Quetta Dry Fruit Home Page](screenshots/home.png)

### Products

![Products Page](screenshots/products.png)

### Product Details

![Product Details](screenshots/product-details.png)

### Shopping Cart

![Shopping Cart](screenshots/cart.png)

### Checkout

![Checkout Page](screenshots/checkout.png)

### Admin Dashboard

![Admin Dashboard](screenshots/admin-dashboard.png)

---

## 🚀 About the Project

**Quetta Dry Fruit** is a full-stack e-commerce website created to simulate a real-world online dry-fruit store.

The application allows customers to browse products, view detailed product information, select different quantities and weights, manage their shopping cart, and place orders.

The project also includes a dedicated **admin panel** where administrators can manage products, monitor inventory, view orders, and update order statuses.

The goal of the project was to build a complete web application rather than just a static frontend, including the backend logic, database relationships, shopping cart functionality, checkout process, and administrative management.

---

## ✨ Features

### 🛍️ Customer Side

* Modern responsive homepage
* Product catalog
* Product categories
* Product search/filtering
* Product detail pages
* Product images
* Product descriptions
* Product origin information
* Nutritional information
* Storage information
* Shelf-life information
* Weight-based purchasing
* Dynamic price calculation
* Shopping cart
* Increase/decrease product quantity
* Remove products from cart
* Cart total calculation
* Checkout form
* Order placement
* Order confirmation page
* Contact form

### 🔐 Admin Panel

* Admin authentication
* Protected admin routes
* Admin dashboard
* Revenue statistics
* Total order statistics
* Product statistics
* Low-stock monitoring
* Product management
* Add products
* Edit products
* Delete products
* Inventory management
* Recent orders
* Order management
* Order status updates

### 📦 Order Management

Orders can have three different statuses:

* **Pending**
* **Completed**
* **Cancelled**

The system separates overall order information from individual order items using the `orders` and `order_items` tables.

---

## 🛠️ Technologies Used

| Technology                 | Purpose                       |
| -------------------------- | ----------------------------- |
| **Python**                 | Backend programming           |
| **Flask**                  | Web framework                 |
| **MySQL**                  | Database                      |
| **HTML5**                  | Page structure                |
| **CSS3**                   | Styling and responsive design |
| **Jinja2**                 | Dynamic HTML templates        |
| **MySQL Connector/Python** | Flask ↔ MySQL communication   |
| **python-dotenv**          | Environment configuration     |

---

## 🏗️ Application Architecture

The application follows a simple full-stack architecture:

```text
                    ┌─────────────────────┐
                    │      Customer       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   HTML / CSS /      │
                    │   Jinja Templates   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │       Flask         │
                    │      Backend        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │        MySQL        │
                    │      Database       │
                    └─────────────────────┘
```

---

## 🛒 Customer Order Flow

```text
Home
  │
  ▼
Products
  │
  ▼
Product Details
  │
  ▼
Select Weight / Quantity
  │
  ▼
Add to Cart
  │
  ▼
Shopping Cart
  │
  ▼
Checkout
  │
  ▼
Place Order
  │
  ├──────────────► orders
  │
  └──────────────► order_items
                       │
                       ▼
                 Order Success
```

---

## 🔧 Admin Workflow

```text
Admin Login
     │
     ▼
Admin Dashboard
     │
     ├──► Manage Products
     │       ├── Add
     │       ├── Edit
     │       └── Delete
     │
     └──► Manage Orders
             └── Update Status
                    │
                    ├── Pending
                    ├── Completed
                    └── Cancelled
```

---

## 🗄️ Database

The project uses **MySQL** for persistent data storage.

### Main Tables

```text
admin
categories
products
contacts
orders
order_items
```

### Database Relationships

```text
categories
     │
     │ category_id
     ▼
products
     │
     │ product_id
     ▼
order_items
     │
     │ order_id
     ▼
orders
```

### `admin`

Stores administrator login information.

### `categories`

Stores product categories.

### `products`

Stores information about products, including:

* Name
* Category
* Description
* Origin
* Price per kilogram
* Stock quantity
* Image
* Nutritional information
* Storage information
* Shelf life

### `orders`

Stores the overall customer order:

* Customer name
* Customer email
* Customer phone
* Customer address
* Total amount
* Order status
* Creation date

### `order_items`

Stores the individual products included in each order:

* Order ID
* Product ID
* Weight
* Quantity
* Price

### `contacts`

Stores messages submitted through the contact form.

---

## 📁 Project Structure

```text
quetta-dry-fruit/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── home.png
│   ├── products.png
│   ├── product-details.png
│   ├── cart.png
│   ├── checkout.png
│   ├── order-success.png
│   ├── admin-login.png
│   ├── admin-dashboard.png
│   ├── order-management.png
│   └── contact.png
│
├── static/
│   ├── style.css
│   ├── scripts.js
│   └── images/
│
└── templates/
    ├── base.html
    ├── index.html
    ├── products.html
    ├── product_details.html
    ├── cart.html
    ├── checkout.html
    ├── order_success.html
    ├── contact.html
    ├── admin_login.html
    ├── admin_dashboard.html
    └── ...
```

> The exact template and static files may vary slightly depending on the current version of the project.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd quetta-dry-fruit
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Database credentials should be stored in a `.env` file rather than directly inside the source code.

Example:

```env
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=your_database
```

> Use the exact environment-variable names configured in your `app.py`.

The `.env` file should **never be committed to GitHub**.

---

## 🗃️ Database Setup

1. Install and run MySQL.
2. Create the project database.
3. Create the required tables:

   * `admin`
   * `categories`
   * `products`
   * `contacts`
   * `orders`
   * `order_items`
4. Configure the database credentials in `.env`.
5. Add your categories and products.

---

## ▶️ Running the Application

Activate the virtual environment and run:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000/
```

---

## 🔐 Admin Access

The administrator uses a separate login page.

After authentication, the administrator can access the dashboard and manage:

* Products
* Inventory
* Orders
* Order statuses

Administrative routes are protected using Flask sessions so unauthenticated users cannot directly access the admin dashboard.

---

## 📱 Responsive Design

The application has been tested across different screen sizes, including:

* Desktop
* Tablet
* Mobile

The customer-facing pages and administrative interface are designed to remain usable on smaller screens.

---

## 🧪 Testing

The following major workflows have been tested:

* [x] Homepage
* [x] Product browsing
* [x] Product details
* [x] Product search/filtering
* [x] Weight selection
* [x] Add to cart
* [x] Cart quantity updates
* [x] Cart item deletion
* [x] Checkout
* [x] Order placement
* [x] Order database insertion
* [x] Order success page
* [x] Admin login
* [x] Admin logout
* [x] Admin dashboard
* [x] Add product
* [x] Edit product
* [x] Delete product
* [x] Inventory management
* [x] Low-stock detection
* [x] Order management
* [x] Order status updates
* [x] Contact form
* [x] Contact database insertion
* [x] Protected admin routes
* [x] Responsive layouts

---

## 🔒 Security Considerations

The application includes several basic security practices:

* Session-based admin authentication
* Protected administrative routes
* Parameterized SQL queries
* Environment variables for database credentials
* `.env` excluded from version control

For a production deployment, additional security measures such as CSRF protection, stronger authentication, HTTPS, secure cookies, input validation, and production-grade server configuration would be recommended.

---

## 📸 Additional Screenshots

### Admin Login

![Admin Login](screenshots/admin-login.png)

### Order Management

![Order Management](screenshots/order-management.png)

### Order Success

![Order Success](screenshots/order-success.png)

### Contact

![Contact](screenshots/contact.png)

---

## 🎯 What I Learned

Building this project provided practical experience with:

* Flask application development
* Backend routing
* Jinja2 templating
* MySQL database design
* SQL queries
* Database relationships
* CRUD operations
* Session management
* Shopping cart implementation
* Order processing
* Form handling
* Inventory management
* Admin authentication
* Responsive web design
* Connecting frontend and backend components

---

## 🔮 Future Improvements

Potential improvements for future versions include:

* Online payment integration
* Customer accounts and authentication
* Customer order history
* Order tracking
* Email order notifications
* Product reviews and ratings
* Wishlist functionality
* Advanced sales analytics
* Product stock alerts
* Production deployment
* REST API integration

---

## 📌 Project Status

**Completed — Portfolio Project**

The current version provides a functional full-stack e-commerce experience with customer shopping, checkout and order processing, MySQL database integration, inventory management, and an administrative dashboard.

---

## 👨‍💻 Author

**Muhammad Abbas**

Computer Science Student

Built as a personal full-stack development project to gain practical experience in Flask, MySQL, backend development, database design, and e-commerce application development.
