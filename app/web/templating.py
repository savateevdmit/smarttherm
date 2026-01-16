from fastapi.templating import Jinja2Templates
from app.config import settings

templates = Jinja2Templates(directory="app/templates")


def _media_url(name) -> str:
    """
    DB stores media names as integers WITHOUT extension.
    URL and disk use .jpg: /media/<id>.jpg
    """
    if name is None:
        return ""
    try:
        num = int(name)
    except Exception:
        return ""
    return f"/media/{num}.jpg"


templates.env.globals["media_url"] = _media_url
templates.env.globals["app_settings"] = settings