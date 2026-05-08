"""
WSGI config for moov_money_project project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moov_money_project.settings')

application = get_wsgi_application()
