"""
WSGI config for UAF University Website Replica project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'uaf_project.settings')

application = get_wsgi_application()
