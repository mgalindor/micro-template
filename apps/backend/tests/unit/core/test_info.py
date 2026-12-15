import httpx
from fastapi import FastAPI

from backend.core.info import router as info_router


async def test_info_returns_name_and_version() -> None:
    app = FastAPI()
    app.include_router(info_router, prefix="/api")

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://testserver"
    ) as client:
        response = await client.get("/api/info")

    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "backend"
    assert body["version"]
