# Ryu Controller Logic for SDN-IntelliGuard
from ryu.base import app_manager

class IntelliGuardController(app_manager.RyuApp):
    def __init__(self, *args, **kwargs):
        super(IntelliGuardController, self).__init__(*args, **kwargs)
