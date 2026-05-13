from sqlite3 import connect, Row


class Database:
    """Classe responsável por todas as operações no banco de dados."""

    def __init__(self, db_filename='merenda.db'):
        self.db_filename = db_filename
        self.initialize()

    def get_connection(self):
        conn = connect(self.db_filename)
        conn.row_factory = Row
        return conn

    def initialize(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            self._create_tables(cursor)
            self._migrate_old_alunos(cursor)
            self._seed_estoque(cursor)

    def _create_tables(self, cursor):
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS escolas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                localizacao TEXT NOT NULL,
                modalidade TEXT NOT NULL,
                quantidade_alunos INTEGER NOT NULL DEFAULT 0
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estoque (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT NOT NULL,
                quantidade INTEGER NOT NULL
            )
        ''')

    def _table_exists(self, cursor, table_name):
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name = ?",
            (table_name,)
        )
        return cursor.fetchone() is not None

    def _migrate_old_alunos(self, cursor):
        if not self._table_exists(cursor, 'alunos'):
            return

        cursor.execute('PRAGMA table_info(escolas)')
        columns = [row[1] for row in cursor.fetchall()]
        if 'quantidade_alunos' not in columns:
            cursor.execute('ALTER TABLE escolas ADD COLUMN quantidade_alunos INTEGER NOT NULL DEFAULT 0')

        cursor.execute('SELECT escola, SUM(quantidade) FROM alunos GROUP BY escola')
        for escola, total in cursor.fetchall():
            cursor.execute(
                'UPDATE escolas SET quantidade_alunos = ? WHERE nome = ?',
                (total or 0, escola)
            )
        cursor.connection.commit()

    def _seed_estoque(self, cursor):
        cursor.execute('SELECT COUNT(*) FROM estoque')
        estoque_count = cursor.fetchone()[0]
        if estoque_count == 0:
            cursor.executemany(
                'INSERT INTO estoque(produto, quantidade) VALUES (?, ?)',
                [
                    ('Arroz', 300),
                    ('Feijão', 120),
                    ('Leite', 40)
                ]
            )

    def fetchall(self, query, params=()):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            return cursor.execute(query, params).fetchall()

    def fetchone(self, query, params=()):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            return cursor.execute(query, params).fetchone()

    def add_escola(self, nome, localizacao, modalidade, quantidade_alunos):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO escolas(nome, localizacao, modalidade, quantidade_alunos) VALUES (?, ?, ?, ?)',
                (nome, localizacao, modalidade, quantidade_alunos)
            )
            conn.commit()

    def list_escolas(self):
        return self.fetchall('SELECT * FROM escolas')

    def list_estoque(self):
        return self.fetchall('SELECT * FROM estoque')

    def count_escolas(self):
        return self.fetchone('SELECT COUNT(*) FROM escolas')[0]

    def total_alunos(self):
        return self.fetchone('SELECT COALESCE(SUM(quantidade_alunos), 0) FROM escolas')[0]

    def modalidades_por_escola(self):
        return self.fetchall('SELECT modalidade, COUNT(*) FROM escolas GROUP BY modalidade')
