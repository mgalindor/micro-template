"""Application info (name and version), similar to Spring's /actuator/info."""

from importlib.metadata import version

from fastapi import APIRouter

from backend.core.models import CoreModel

router = APIRouter(tags=["info"])

APP_NAME = "backend"


class InfoResponse(CoreModel):
    name: str
    version: str


@router.get("/info", response_model=InfoResponse)
async def get_info() -> InfoResponse:
    return InfoResponse(name=APP_NAME, version=version(APP_NAME))
