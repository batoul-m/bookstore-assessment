import mysql.connector
from mysql.connector import errorcode


class DatabaseConnection:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(
        self,
        host="localhost",
        user="root",
        password="123456",
        database_name="bookstore_db",
    ):
        if hasattr(self, "_initialized") and self._initialized:
            return

        self.host = host
        self.user = user
        self.password = password
        self.database_name = database_name
        self.conn = None
        self._initialized = True

        self._setup()

    def _setup(self):
        """Create DB and table."""
        try:
            server_conn = mysql.connector.connect(
                host=self.host, user=self.user, password=self.password
            )
            s_cursor = server_conn.cursor()
            s_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database_name}")
            s_cursor.close()
            server_conn.close()


            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database_name,
            )

            cursor = self.conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS books (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255),
                    price FLOAT
                )
                """
            )
            cursor.close()
            self.conn.commit()

        except mysql.connector.Error as err:
            print(f"[DB ERROR] {err}")
            raise

    def __enter__(self):
        return self.conn

    def __exit__(self, exc_type, exc, tb):
        if exc_type:
            self.conn.rollback()
        else:
            self.conn.commit()
