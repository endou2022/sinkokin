# ---------------------------------------------------------------------------
# 定数 (python に定数という概念はないが)
# ---------------------------------------------------------------------------
__soft_name__ = '新古今和歌集データベース'
__version__ = '2.0'
__description__ = '新古今和歌集データベース'
__copyright__ = '(C)Copyright 2025 Y.Endou All rights reserved.'
software = f"{__soft_name__} {__version__}"
footer_str = f"{__soft_name__} ver. {__version__} {__copyright__}"
# ---------------------------------------------------------------------------
# データベースへの接続パラメータ
# conn = mydb.connect(**config.database) として使う
# STRICT_TRANS_TABLES(厳密モード)をはずして、超過文字を入力したときにエラーを出さない（超過分切り捨て）ようにしている
database = {"host": 'mariadb',       # データベースのアドレス dockerなので、IPアドレスではない
            "port": '3306',          # MySQL(mariadb)のポート番号 compose.yml で設定
            "user": 'sinkokin',
            "password": 'sinkokin',
            "database": 'sinkokin',
            "sql_mode": 'ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION',
            "charset": 'utf8mb4',    # mysql.connector-python のバージョンが 9.0.0 になってから、キャラクターセットと照合順を指定する必要がある
            "collation": 'utf8mb4_unicode_ci'}
# ---------------------------------------------------------------------------
# 共通変数
# import config と読み込んで、config.変数名でアクセスする
# ---------------------------------------------------------------------------
env_j2 = ""
# ---------------------------------------------------------------------------
