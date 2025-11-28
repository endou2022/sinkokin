# ---------------------------------------------------------------------------
# 検索画面ルーチン
# ---------------------------------------------------------------------------
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from prog import config

router = APIRouter(tags=['検索画面'])
# --------------------------------------------------
@router.get('/')
def main() -> HTMLResponse:
    '''検索画面を出力する
    '''
    # HTMLページ 作成
    template = config.env_j2.get_template('html10.j2')
    html = template.render(poems_num=-1)

    # データを返す
    return HTMLResponse(content=html)
# --------------------------------------------------
