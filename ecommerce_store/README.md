# Wavelength Audio — Django E-commerce Demo

A small but complete e-commerce site: product catalog, product detail pages,
session-based shopping cart, checkout, order processing with stock tracking,
and user registration/login. Built with Django 4.2 and SQLite, no frontend
framework required (plain HTML templates + one CSS file + a little JS).

## Project layout

```
ecommerce_store/
├── manage.py
├── requirements.txt
├── core/                  # project settings & root URLs
├── store/                 # the app: models, views, cart, templates, static
│   ├── models.py          # Category, Product, Order, OrderItem
│   ├── cart.py            # session-based cart class
│   ├── views.py           # listing, detail, cart, checkout, auth, orders
│   ├── forms.py           # RegisterForm, CheckoutForm
│   ├── admin.py           # admin panel config for managing products/orders
│   ├── fixtures/initial_data.json   # sample categories & products
│   ├── templates/store/   # all HTML templates
│   └── static/store/      # style.css + main.js
```

## Setup

1. **Create a virtual environment and install dependencies**

   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run migrations**

   ```bash
   python manage.py migrate
   ```

3. **Load sample products** (8 products across 4 categories)

   ```bash
   python manage.py loaddata store/fixtures/initial_data.json
   ```

4. **Create an admin account** (to manage products/orders from `/admin/`)

   ```bash
   python manage.py createsuperuser
   ```

5. **Run the dev server**

   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/`.

## What's implemented

- **Product listings** — home page with category filter chips and a search box.
- **Product detail page** — price, stock, description, quantity selector, add-to-cart.
- **Shopping cart** — session-based, works for guests, persists across pages; update quantity / remove line items.
- **User registration/login** — Django's built-in auth system, custom-styled templates.
- **Order processing** — checkout form (shipping details) → creates an `Order` + `OrderItem`s, decrements product stock inside a DB transaction, re-validates stock at submit time, then shows a confirmation page.
- **Order history** — logged-in users can see their past orders at `/orders/`.
- **Admin panel** (`/admin/`) — add/edit products, categories, and view orders with inline order items.

## Adding your own product images

Product images are optional (`Product.image`). To add real images, either:
- Upload them through `/admin/` when editing a product (requires `Pillow`, already in `requirements.txt`), or
- Set `image` in `store/fixtures/initial_data.json` if you pre-place files under `media/products/`.

Without an image, product cards/detail pages show a "NO IMAGE" placeholder.

## Notes on the cart implementation

The cart lives in `request.session['cart']` as `{product_id: {quantity, price}}`,
managed by the `Cart` class in `store/cart.py`. This means:
- Carts work without logging in.
- The cart survives a login (Django keeps the session).
- Stock is only checked/decremented at checkout time, not when adding to cart, so two users can both add the same low-stock item to their cart — the second one to check out will see a "not enough stock" message and be sent back to their cart.

## Going further

This is a learning/demo-scale project (SQLite, `DEBUG=True`, no payment gateway).
Before deploying for real: switch to Postgres, add a real payment integration
(Stripe Checkout is the easiest fit here), set `DEBUG=False` with a proper
`SECRET_KEY` and `ALLOWED_HOSTS`, and serve static/media files via
whitenoise or a CDN/S3 instead of Django's dev server.
