import os
from workers import WorkerEntrypoint
import asgi

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from config.asgi import application


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return await asgi.fetch(application, request.js_object, self.env)
