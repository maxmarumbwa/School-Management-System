from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Enterprise-ready user model.
    Roles handled via Django Groups.
    """

    pass
