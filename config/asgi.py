import utils.session
import os

import django
from channels.http import AsgiHandler
from channels.routing import ProtocolTypeRouter

import utils.transport
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

application = ProtocolTypeRouter(
    {
        "http": AsgiHandler(),
        # Just HTTP for now. (We can add other protocols later.)
    }
)
