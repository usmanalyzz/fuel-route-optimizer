"""
ASGI config for Fuel Route Optimizer.

Exposes the ASGI callable as ``application`` for async servers
(e.g. uvicorn, daphne).
"""
import os

from django.core.asgi import get_asgi_application

import utils.transport
import utils.session
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_asgi_application()
