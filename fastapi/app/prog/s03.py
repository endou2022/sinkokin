# ---------------------------------------------------------------------------
# 番号指定表示ルーチン
# ---------------------------------------------------------------------------
import mysql.connector as mydb
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from prog import config

router = APIRouter(tags=['歌番号指定表示'])
# --------------------------------------------------
@router.get('/search3')
def search3(Start:int=1, End:int=1) -> HTMLResponse:
    '''
    番号指定表示。歌の番号とIDは違う値

    Args:
        Start (int): 表示開始歌番号
        End (int): 表示終了歌番号

    Returns:
        HTMLResponse: 検索された歌
    '''
    Start = min(max(Start, 1), 1990)
    End   = min(max(End, 1),   1990)
    if Start > End:
        Start , End = End , Start

    sql =  "SELECT `id`,`巻数`,`巻名`,`番号`,`歌` FROM shinkokintable WHERE `番号` BETWEEN %s AND %s ORDER BY `番号` "
    params = (Start, End)

    conn = mydb.connect(**config.database)
    cur = conn.cursor(dictionary=True)
    cur.execute(sql, params)
    japanese_poem = cur.fetchall()
    cur.close()
    conn.close()

    poems_num = len(japanese_poem)
    for poem in japanese_poem:
        poem['歌'] = '<div class="poem"><a href="/view/' + str(poem['id']) + '" target="_blank">' + str(poem['歌']) + '</a></div>'
        poem.pop('id')

    template = config.env_j2.get_template('html10.j2')
    result = template.render(poems=japanese_poem, poems_num=poems_num, Start=Start, End=End)

    return HTMLResponse(result)
# --------------------------------------------------
