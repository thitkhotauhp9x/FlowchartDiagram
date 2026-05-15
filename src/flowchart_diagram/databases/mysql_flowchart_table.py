from typing import Iterable, Callable
import functools

import mysql.connector
from hat.cat.diagrams.flowchart.databases.base_flowchart_table import BaseFlowchartTable


def execute[**P](db, params):
    def decorator(func: Callable[P, str]):
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> str:
            result = func(*args, **kwargs)
            try:
                db.cursor().execute(result, params=params)
                db.commit()
            except Exception as e:
                print(e)
            return result

        return wrapper

    return decorator


class MysqlFlowchartTable(BaseFlowchartTable):
    DATABASE = "flowchart_db"
    TABLE = "flowchart_table"
    SESSION_ID_COL = "session_id"
    FLOWCHART_COL = "flowchart"

    def __init__(self, user: str, password: str, host: str):
        config = {"user": user, "password": password, "host": host}

        self._db = mysql.connector.connect(**config)
        self._cursor = self._db.cursor()

        try:
            self._db.database = MysqlFlowchartTable.DATABASE
        except mysql.connector.errors.ProgrammingError as e:
            print(e)
            self._create_database()

        self._create_table()

    def _create_database(self) -> None:
        sql = f"CREATE DATABASE {MysqlFlowchartTable.DATABASE} DEFAULT CHARACTER SET 'utf8'"
        try:
            self._cursor.execute(sql)
            self._db.commit()
            self._db.database = MysqlFlowchartTable.DATABASE
        except mysql.connector.errors.DatabaseError as e:
            print(e)

    def _create_table(self) -> None:
        create_flowcharts = (
            f"CREATE TABLE IF NOT EXISTS `{MysqlFlowchartTable.TABLE}` ("
            f" `{MysqlFlowchartTable.SESSION_ID_COL}` TEXT NOT NULL,"
            f" `{MysqlFlowchartTable.FLOWCHART_COL}` TEXT NOT NULL,"
            f" PRIMARY KEY (`{MysqlFlowchartTable.SESSION_ID_COL}`)"
            ") ENGINE=InnoDB"
        )
        self._cursor.execute(create_flowcharts)
        self._db.commit()

    def insert_row(self, session_id: str, flowchart: str) -> None:
        sql = (
            f"INSERT INTO {MysqlFlowchartTable.TABLE}"
            f" ({MysqlFlowchartTable.SESSION_ID_COL}, {MysqlFlowchartTable.FLOWCHART_COL})"
            f" VALUES (%s, %s)"
        )

        add_flowchart_params = (session_id, flowchart)
        try:
            self._cursor.execute(sql, params=add_flowchart_params)
            self._db.commit()
        except mysql.connector.errors.IntegrityError as e:
            print(e)

    def update_flowchart(self, session_id: str, flowchart: str) -> None:
        sql = (
            f"UPDATE {MysqlFlowchartTable.TABLE}"
            f" SET {MysqlFlowchartTable.FLOWCHART_COL} = %s"
            f" WHERE {MysqlFlowchartTable.SESSION_ID_COL} = %s"
        )
        self._cursor.execute(sql, params=(flowchart, session_id))
        self._db.commit()

    def select_flowchart(self, session_id: str) -> str:
        sql = (
            f"SELECT {MysqlFlowchartTable.FLOWCHART_COL}"
            f" FROM {MysqlFlowchartTable.TABLE}"
            f" WHERE {MysqlFlowchartTable.SESSION_ID_COL} = %s"
        )
        self._cursor.execute(sql, params=(session_id,))
        assert isinstance(self._cursor, Iterable)
        for row in self._cursor:
            return row
        raise RuntimeError("No flowchart found")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._cursor.close()
        self._db.close()
