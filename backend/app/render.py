"""Serve the portals and API from the same HTTPS origin in the Render image."""
import re

from starlette.exceptions import HTTPException
from starlette.staticfiles import StaticFiles

from app.main import app


class PortalFiles(StaticFiles):
    async def get_response(self, path, scope):
        try:
            response = await super().get_response(path, scope)
        except HTTPException as error:
            if error.status_code != 404 or path == 'api' or path.startswith(('api/', 'assets/')):
                raise
            if scope['method'] not in ('GET', 'HEAD') or '.' in path.rsplit('/', 1)[-1]:
                raise
            response = await super().get_response('index.html', scope)
        # Vite changes the filename whenever the public bundle changes.
        if (response.status_code in (200, 304)
                and re.fullmatch(r'assets/[\w.-]+-[\w-]{8}\.(?:js|css)', path)):
            response.headers['Cache-Control'] = 'public, max-age=31536000, immutable'
        response.headers['Content-Security-Policy'] = (
            "default-src 'self'; script-src 'self' https://accounts.google.com/gsi/client; "
            "style-src 'self' 'unsafe-inline' https://accounts.google.com/gsi/style; "
            "img-src 'self' data:; connect-src 'self' wss: https://accounts.google.com/gsi/; "
            "frame-src https://accounts.google.com/gsi/; frame-ancestors 'none'; "
            "base-uri 'self'; form-action 'self'"
        )
        return response


app.mount('/', PortalFiles(directory='web', html=True), name='portals')
