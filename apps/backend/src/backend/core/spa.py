"""Sirve el build estatico del SPA (Vite) desde la propia app de FastAPI."""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, Response

from backend.core.models import problem_response

# Vite emite bajo assets/ los archivos con hash de contenido: su nombre cambia
# cuando cambia el contenido, asi que se pueden cachear para siempre.
_HASHED_ASSETS_DIR = "assets"
_IMMUTABLE_CACHE_CONTROL = "public, max-age=31536000, immutable"
# index.html y los archivos de public/ conservan su nombre entre despliegues:
# el navegador debe revalidarlos para no seguir usando una version anterior.
_REVALIDATE_CACHE_CONTROL = "no-cache"


def register_spa(app: FastAPI, static_dir: Path) -> None:
    """Registra el fallback del SPA; debe llamarse despues de los routers de la API.

    Cualquier ruta GET/HEAD fuera de /api devuelve el archivo estatico si existe
    (favicon, icons, assets con hash) o index.html si no, para que React Router
    resuelva el ruteo en el cliente.
    """
    static_dir = static_dir.resolve()

    @app.api_route(
        "/{full_path:path}", methods=["GET", "HEAD"], include_in_schema=False
    )
    async def serve_spa(full_path: str, request: Request) -> Response:
        if full_path == "api" or full_path.startswith("api/"):
            return problem_response(
                request,
                status_code=404,
                title="Not Found",
                detail="No API route matches this path.",
                type_="urn:problem-type:route-not-found",
            )

        candidate = (static_dir / full_path).resolve()
        # is_relative_to descarta rutas con .. que escapen del directorio estatico.
        if candidate.is_file() and candidate.is_relative_to(static_dir):
            cache_control = (
                _IMMUTABLE_CACHE_CONTROL
                if candidate.is_relative_to(static_dir / _HASHED_ASSETS_DIR)
                else _REVALIDATE_CACHE_CONTROL
            )
            return FileResponse(candidate, headers={"Cache-Control": cache_control})

        return FileResponse(
            static_dir / "index.html",
            headers={"Cache-Control": _REVALIDATE_CACHE_CONTROL},
        )
