# Commerce

A Django-based e-commerce application developed as a portfolio project,
with a focus on maintainability, security, and automated testing.

## Technology Stack

- Python 3.13
- Django 5.2 LTS
- SQLite
- phonenumbers
- python-dotenv
- Git and GitHub

## Implemented Features

- Custom user model with phone-number authentication identifier
- E.164 phone number normalization
- Persian digit support
- Custom user manager
- Secure password hashing
- Customized Django administration
- Environment-based configuration
- Automated tests for user models, forms, and admin permissions

## Local Development Setup

Clone the repository:

```bash
git clone https://github.com/mohammad82aminn/django-ecommerce-portfolio.git
cd django-ecommerce-portfolio
```

Create and activate a virtual environment on Windows:

```bat
py -3.13 -m venv .venv
.venv\Scripts\activate.bat
```

Install dependencies:

```bat
python -m pip install -r requirements.txt
```

Create the local environment configuration:

```bat
copy .env.example .env
```

Generate a secret key:

```bat
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Set `DJANGO_SECRET_KEY` in `.env` to the generated value.
Keep the `.env` file private.

Apply database migrations:

```bat
python manage.py migrate
```

Create an administrator:

```bat
python manage.py createsuperuser
```

Start the development server:

```bat
python manage.py runserver 8901
```

## Testing

```bat
python manage.py check
python manage.py test accounts
```

## Development Status

The user model and administration infrastructure are implemented.

Planned features:

- Phone-based OTP verification
- Customer registration and login
- Password recovery
- Product catalog
- Shopping cart
- Order management
- Payment integration

## Development Standards

- PEP 8
- Separation of concerns
- Secure configuration
- Automated testing
- Version control
