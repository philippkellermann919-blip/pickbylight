import os
import sys
from django.urls import re_path
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Add project root to sys.path so Django modules can be imported
sys.path.insert(0, BASE_DIR)
from pickcontrol.consumers import HardwareConsumer

websocket_urlpatterns = [
    re_path(r"ws/hardware/$", HardwareConsumer.as_asgi()),
]