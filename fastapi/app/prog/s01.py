# ---------------------------------------------------------------------------
# 検索ルーチン
# ---------------------------------------------------------------------------
import mysql.connector as mydb
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse

from prog import config

router = APIRouter(tags=['キーワード検索'])
# --------------------------------------------------
@router.get('/search1')
def search1(Key:str="") -> HTMLResponse:
    '''
    キーワードによる検索

    Args:
        Key (str): 検索キーワード。スペースで区切って複数のキーワードが可能

    Returns:
        検索された歌
    '''
    if Key == "":
        raise HTTPException(status_code=422, detail="キーワードがありません")

    sql =  "SELECT `id`,`巻数`,`巻名`,`番号`,`歌` " \
            "FROM ( " \
            "      SELECT `id`,         `巻数`,`巻名`,`見出`,`番号`,`詞書`,`詠者`,`歌`,`左注`, " \
            "             CONCAT_WS(' ',`巻数`,`巻名`,`見出`,`番号`,`詞書`,`詠者`,`歌`,`左注`) AS ColumnX " \
            "      FROM shinkokintable " \
            "     ) AS TableX "

    conn = mydb.connect(**config.database)
    cur = conn.cursor(dictionary=True)
    where = []
    params = []
    keywords = Key.split()
    for key in keywords:
        where.append("(ColumnX LIKE %s)")
        params.append("%" + key + "%")
    sql = sql + "WHERE " + " AND ".join(where) + " ORDER BY `巻数`,`番号` "
    cur.execute(sql, params)
    japanese_poem = cur.fetchall()
    cur.close()
    conn.close()

    poems_num = len(japanese_poem)
    if poems_num == 0:
        japanese_poem = None
    else:
        for poem in japanese_poem:
            poem['歌'] = '<div class="poem"><a href="/view/' + str(poem['id']) + '" target="_blank">' + str(poem['歌']) + '</a></div>'
            poem.pop('id')

    template = config.env_j2.get_template('html10.j2')
    result = template.render(poems=japanese_poem, Key=" ".join(keywords), poems_num=poems_num)

    return HTMLResponse(result)
# --------------------------------------------------
