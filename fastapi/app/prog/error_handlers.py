# ---------------------------------------------------------------------------
# FastAPI カスタムエラーハンドラー
# Claude 2025/11/06 を改良した
# ---------------------------------------------------------------------------
from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from prog import config

# テンプレートディレクトリの設定
templates = Jinja2Templates(directory="templates")

# ---------------------------------------------------------------------------
async def http_exception_handler(request: Request, exc: HTTPException):
    """
    HTTPExceptionのハンドラー（400番台のエラー）
    """
    return templates.TemplateResponse(
        "error.j2",
        {
            "request": request,
            "status_code": exc.status_code,
            "message": exc.detail,
            "title": f"エラー {exc.status_code}",
            "footer_str": config.footer_str
        },
        status_code=exc.status_code
    )


# ---------------------------------------------------------------------------
async def general_exception_handler(request: Request, exc: Exception):
    """
    予期しないエラーのハンドラー（500番台のエラー）
    """
    return templates.TemplateResponse(
        "error.j2",
        {
            "request": request,
            "status_code": 500,
            "message": "内部サーバーエラーが発生しました",
            "title": "エラー 500",
            "footer_str": config.footer_str
        },
        status_code=500
    )


# ---------------------------------------------------------------------------
async def validation_exception_handler(request: Request, exc: Exception):
    """
    バリデーションエラーのハンドラー（422エラー）
    """
    return templates.TemplateResponse(
        "error.j2",
        {
            "request": request,
            "status_code": 422,
            "message": "入力データの検証に失敗しました",
            "title": "エラー 422",
            "footer_str": config.footer_str
        },
        status_code=422
    )


# ---------------------------------------------------------------------------
def register_error_handlers(app:FastAPI):
    """
    エラーハンドラーをFastAPIアプリに登録する関数
    """
    from fastapi.exceptions import RequestValidationError

    # 400番台のHTTPエラー
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)

    # バリデーションエラー（422）
    app.add_exception_handler(RequestValidationError, validation_exception_handler)

    # 500番台の予期しないエラー
    app.add_exception_handler(Exception, general_exception_handler)

# ---------------------------------------------------------------------------
