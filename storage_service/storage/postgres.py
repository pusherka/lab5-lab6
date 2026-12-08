import psycopg

from storage_service.domain.service import Item


class PostgresRepository:
    def __init__(self, database_url: str) -> None:
        self.database_url = database_url

    def init(self) -> None:
        with psycopg.connect(self.database_url) as connection:
            connection.execute(
                "CREATE TABLE IF NOT EXISTS items ("
                "id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
                "name TEXT NOT NULL)"
            )

    def healthy(self) -> bool:
        try:
            with psycopg.connect(self.database_url) as connection:
                connection.execute("SELECT 1")
            return True
        except psycopg.Error:
            return False

    def create(self, name: str) -> Item:
        with psycopg.connect(self.database_url) as connection:
            row = connection.execute(
                "INSERT INTO items (name) VALUES (%s) RETURNING id, name", (name,)
            ).fetchone()
        assert row is not None
        return Item(id=row[0], name=row[1])

    def get(self, item_id: int) -> Item | None:
        with psycopg.connect(self.database_url) as connection:
            row = connection.execute(
                "SELECT id, name FROM items WHERE id = %s", (item_id,)
            ).fetchone()
        return None if row is None else Item(id=row[0], name=row[1])
