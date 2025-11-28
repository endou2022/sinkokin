# ---------------------------------------------------------------------------
# 表示ルーチン
# ---------------------------------------------------------------------------
import mysql.connector as mydb
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse

from prog import config

router = APIRouter(tags=['和歌表示'])
# --------------------------------------------------
@router.get('/view/{id}')
def view(id:int) -> HTMLResponse:
    '''
    指定された番号の和歌を表示する

    Args:
        id (int): `番号`

    Returns:
        HTMLResponse: 和歌の詳細な内容
    '''
    if id <= 0 or id > 1985:
        raise HTTPException(status_code=422, detail="番号が正しくありません")

    sql =  "SELECT * FROM shinkokintable WHERE `id` = %s"

    conn = mydb.connect(**config.database)
    cur = conn.cursor(dictionary=True)
    param = (id,)
    cur.execute(sql, param)
    japanese_poem = cur.fetchone()
    cur.close()
    conn.close()

    japanese_poem.pop('id')
    template = config.env_j2.get_template('html20.j2')
    result = template.render(poem=japanese_poem)

    return HTMLResponse(result)
# --------------------------------------------------
