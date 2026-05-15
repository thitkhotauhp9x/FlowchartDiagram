import mysql.connector
from collections import UserList


class SessionTable:
    DATABASE = "flowchart_db"
    TABLE = "sessions"
    SESSION_ID_COL = "session_id"
    STATUS_COL = "status"

    def __init__(self, user: str, password: str, host: str) -> None:
        config = {"user": user, "password": password, "host": host}
        self._db = mysql.connector.connect(**config)
        self._cursor = self._db.cursor()

        try:
            self._db.database = SessionTable.DATABASE
        except mysql.connector.errors.ProgrammingError as e:
            print(e)
            self._create_database()

        self._create_table()

    def _create_database(self) -> None:
        sql = f"CREATE DATABASE {SessionTable.DATABASE} DEFAULT CREATE CHARACTER SET 'utf8'"
        try:
            self._cursor.execute(sql)
            self._db.commit()
            self._db.database = SessionTable.DATABASE
        except mysql.connector.errors.DatabaseError as e:
            print(e)

    def _create_table(self) -> None:
        sql = (
            f"CREATE TABLE IF NOT EXISTS `{SessionTable.TABLE}` ("
            f" `{SessionTable.SESSION_ID_COL}` TEXT NOT NULL,"
            f" `{SessionTable.STATUS_COL}` TEXT NOT NULL,"
            f" PRIMARY KEY (`{SessionTable.SESSION_ID_COL}`)"
            f") ENGINE=InnoDB"
        )
        self._cursor.execute(sql)
        self._db.commit()

    def insert_row(self, session_id: str, status: str) -> None:
        sql = (
            f"INSERT INTO {SessionTable.TABLE}"
            f" ({SessionTable.SESSION_ID_COL}, {SessionTable.STATUS_COL})"
            f" VALUES (%s, %s)"
        )
        try:
            self._cursor.execute(sql, params=(session_id, status))
            self._db.commit()
        except mysql.connector.errors.IntegrityError as e:
            print(e)
