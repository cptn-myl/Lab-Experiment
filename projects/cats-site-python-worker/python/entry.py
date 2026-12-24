"""Python Worker. Serves the cat encyclopedia to the main site.

Cloudflare runs this file because python/wrangler.jsonc points at it.
The class shape is the Python version of a Worker fetch handler:

    class Default(WorkerEntrypoint):
        async def fetch(self, request):
            return Response(...)

Visitors do not open this Worker directly. captain-site calls it
through a service binding. The math lives in cats.py, which you can
test without Cloudflare.
"""

import json
from urllib.parse import urlparse

from workers import Response, WorkerEntrypoint

import cats


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        path = urlparse(request.url).path.rstrip("/") or "/"
        try:
            if path == "/cats":
                return Response.json(cats.encyclopedia())
            if path == "/photo/today":
                return Response.json(cats.daily_photo())
        except Exception as exc:
            # Log the reason. Send the visitor a short message only.
            print(json.dumps({"message": "cat math failed", "error": str(exc)}))
            return Response.json({"error": "cat math failed"}, status=500)
        return Response.json({"error": "not found"}, status=404)
