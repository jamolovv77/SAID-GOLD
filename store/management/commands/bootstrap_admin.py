import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the one-time administrator account from deployment environment variables."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        if not username or not password:
            raise CommandError("Set DJANGO_SUPERUSER_USERNAME and DJANGO_SUPERUSER_PASSWORD.")

        user_model = get_user_model()
        lookup = {user_model.USERNAME_FIELD: username}
        if user_model._default_manager.filter(**lookup).exists():
            self.stdout.write(self.style.WARNING("Administrator already exists; left unchanged."))
            return

        create_fields = {user_model.USERNAME_FIELD: username, "password": password}
        email_field = getattr(user_model, "EMAIL_FIELD", "email")
        if any(field.name == email_field for field in user_model._meta.fields):
            create_fields[email_field] = os.environ.get("DJANGO_SUPERUSER_EMAIL", "")

        user_model._default_manager.db_manager().create_superuser(**create_fields)
        self.stdout.write(self.style.SUCCESS("Administrator account created."))
