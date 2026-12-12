# SAID GOLD

Premium Django jewelry store with catalog search/filtering, session cart, guest checkout, WhatsApp order links and Django Admin.

## Run locally
`python -m venv .venv` then activate it, `pip install -r requirements.txt`, `python manage.py migrate`, `python manage.py createsuperuser`, `python manage.py runserver`.

Add products at `/admin/`. Configure `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `WHATSAPP_NUMBER` and optionally `DATABASE_URL` in `.env` for deployment.
