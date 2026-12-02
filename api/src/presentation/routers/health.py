from fastapi import APIRouter
from sqlalchemy import text

from presentation.dependencies import DbSession

router = APIRouter(prefix="/health", tags=["health"])

@router.get("")
def health() -> dict[str, str]:
    """ Check if the API is up """
    return {"status": "ok"}


@router.get("/db")
def health_db(session: DbSession) -> dict[str, str | None]:
    """ Confirm the connection with the database and the PostGIS extension. """
    session.execute(text("SELECT 1"))
    postgis = session.execute(text("SELECT PostGIS_Version()")).scalar()
    return {"status": "ok", "postgis": postgis}
