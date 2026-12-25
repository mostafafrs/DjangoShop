# DjangoShop

**A Django-based E-Commerce Web Application**

DjangoShop is a simple e-commerce web application built with Python and Django. It provides a foundation for an online store, including product browsing, category navigation, product details, user authentication, shopping cart management, and basic order processing.

The project focuses on the core workflow of an online store, with a Persian-localized interface and a Django-powered backend.

---

## Overview

DjangoShop is organized into two main Django applications:

- **`page`** — Handles products, categories, shopping carts, and orders.
- **`contact`** — Handles user registration and contact-related functionality.

The application uses Django's built-in authentication system and SQLite as its default database.

## Features

### Product Management
- Browse available product categories.
- View product details.
- Display product images and descriptions.
- Manage product prices and stock quantities.
- Organize products using categories.
- Generate product URLs using slugs.
- Activate or deactivate products.
- Manage products through Django Admin.

### Shopping Cart
- Add products to the shopping cart.
- Associate shopping carts with authenticated users.
- Track product quantities.
- Check product availability before adding items.
- Calculate order totals based on product prices and quantities.

### Order Management
- Create orders for authenticated users.
- Associate orders with individual users.
- Store multiple products in an order.
- Track order creation dates.
- Maintain a payment-status field.

### Authentication
- User registration.
- Login and logout.
- Django's built-in authentication views.
- Password change and password reset routes.

### Administration
- Manage products and categories.
- Edit product prices directly from the admin list.
- Filter products by category and activation status.
- Manage orders and order items.
- Manage contact messages.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django 5.1.5 | Web framework |
| SQLite | Default database |
| django-render-partial 0.4 | Template rendering support |
| HTML5 | Page structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Bootstrap | Responsive UI components |
| jQuery | JavaScript utilities |
| Owl Carousel | Carousel components |
| Font Awesome | Icons |

---

## Project Structure

```text
DjangoShop/
│
├── contact/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── page/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── test_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   ├── includes/
│   │   └── product.html
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   ├── shared/
│   │   ├── detail.html
│   │   ├── footer.html
│   │   ├── header.html
│   │   ├── index_page.html
│   │   └── product_update.html
│   ├── cart.html
│   ├── category.html
│   ├── index.html
│   ├── single.html
│   └── success.html
│
├── static/
│   ├── fonts/
│   ├── img/
│   ├── js/
│   └── style/
│
├── media/
│   └── img/
│
├── manage.py
├── requirements.txt
└── .gitignore
```

---

## Database Architecture

The project currently contains five main database models.

### 1. ProductCategory

Represents product categories.

| Field | Description |
|---|---|
| `title` | Category title |
| `url_title` | URL-friendly category title |
| `is_active` | Category activation status |
| `is_delete` | Category deletion status |

### 2. Product

Stores the information associated with each product.

| Field | Description |
|---|---|
| `title` | Product title |
| `img` | Product image |
| `category` | Related product category |
| `price` | Product price |
| `stock` | Available inventory |
| `short_description` | Short product description |
| `description` | Full product description |
| `slug` | Unique product URL identifier |
| `is_active` | Product activation status |
| `is_delete` | Product deletion status |

### 3. Order

Represents a customer's order.

| Field | Description |
|---|---|
| `user` | Order owner |
| `created_at` | Order creation date |
| `is_paid` | Order payment status |

### 4. OrderItem

Represents individual products inside an order.

| Field | Description |
|---|---|
| `order` | Related order |
| `product` | Related product |
| `quantity` | Product quantity |

### 5. ContactMessage

Stores messages submitted through the contact functionality.

| Field | Description |
|---|---|
| `name` | Sender's name |
| `email` | Sender's email |
| `message` | Message content |
| `reply` | Administrator's reply |
| `is_read` | Message read status |
| `created_at` | Message creation date |

---

## Application Routes

| URL | Method | Description |
|---|---|---|
| `/` | GET | Store homepage |
| `/<slug>/` | GET | Product details |
| `/edit/<slug>/` | GET / POST | Product update |
| `/add-to-cart/<id>/` | POST | Add product to cart |
| `/cart/` | GET | View shopping cart |
| `/finalize/` | POST | Finalize current order |
| `/contact/` | GET / POST | User registration |
| `/accounts/login/` | GET / POST | User login |
| `/accounts/logout/` | POST | User logout |
| `/accounts/password_change/` | GET / POST | Change password |
| `/accounts/password_reset/` | GET / POST | Password reset |
| `/admin/` | GET | Django administration |

---

## Installation

### Requirements

- Python 3.10 or newer
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mostafafrs/DjangoShop.git
cd DjangoShop
```

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

The project loads its Django secret key from an environment variable.

**Windows (PowerShell):**

```powershell
$env:DJANGO_SECRET_KEY = "your-secret-key"
```

**Linux / macOS:**

```bash
export DJANGO_SECRET_KEY="your-secret-key"
```

Generate a secure secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Never commit your actual secret key to the repository.

### 5. Configure the database

Apply the database migrations:

```bash
python manage.py migrate
```

### 6. Create an administrator

```bash
python manage.py createsuperuser
```

### 7. Collect static files

```bash
python manage.py collectstatic
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application:

**http://127.0.0.1:8000/**

---

## Configuration

The project uses environment-based secret configuration.

Current important settings:

```python
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

DEBUG = False

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

For public deployment, configure `ALLOWED_HOSTS` with the actual domain and configure a production-ready static and media file server.

---

## Current Development Status

DjangoShop implements the basic structure of an online store, but some important e-commerce features are still incomplete.

Current limitations include:

- No real payment gateway integration.
- Order finalization currently changes the `is_paid` field without verifying an actual payment.
- No complete checkout or shipping-address workflow.
- No dedicated cart-item removal or quantity-update functionality.
- Product update views need proper authorization checks.
- Stock restoration and cancellation workflows are not implemented.
- Automated tests are not yet implemented.

These limitations should be addressed before using the application as a public production store.

---

## Security Considerations

Before deploying the application:

- Keep `SECRET_KEY` outside the source code.
- Never enable `DEBUG` in production.
- Configure trusted hostnames.
- Restrict product management views to authorized users.
- Validate order and inventory operations.
- Integrate a verified payment gateway.
- Configure HTTPS and secure cookies.
- Configure production media storage.
- Add automated tests for critical application workflows.

---

## License

No license has been specified for this project yet. All rights remain with the copyright holder unless a license is added to the repository.

---

**Built with Python and Django.**