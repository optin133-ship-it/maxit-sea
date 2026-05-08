"""
ASGI config for moov_money_project project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moov_money_project.settings')

application = get_asgi_application()
