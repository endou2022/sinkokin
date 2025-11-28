# ---------------------------------------------------------------------------
# 新古今和歌集データベース メインルーチン
# ---------------------------------------------------------------------------
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader
from starlette.middleware.base import BaseHTTPMiddleware

from prog import config, s00, s01, s02, s03, s04
from prog.error_handlers import register_error_handlers


# --------------------------------------------------
class MyHeadersMiddleware(BaseHTTPMiddleware):
    '''任意のヘッダーをレスポンスに追加する
    '''

    async def dispatch(self, request, call_next):
        response = await call_next(request)
        # response.headers["Cache-Control"] = "no-cache, no-store"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["X-Content-Type-Options"] = "nosniff"
        return response

# --------------------------------------------------
config.env_j2 = Environment(loader=FileSystemLoader('./templates'), autoescape=True)
config.env_j2.globals['footer_str'] = config.footer_str
app = FastAPI(title=config.__soft_name__, description="", version=config.__version__, license_info={"name": "BSD License"})
# --------------------------------------------------
app.mount(path="/static", app=StaticFiles(directory="static"), name="static")
app.add_middleware(MyHeadersMiddleware)
app.include_router(s00.router)
app.include_router(s01.router)
app.include_router(s02.router)
app.include_router(s03.router)
app.include_router(s04.router)
register_error_handlers(app)
# --------------------------------------------------
