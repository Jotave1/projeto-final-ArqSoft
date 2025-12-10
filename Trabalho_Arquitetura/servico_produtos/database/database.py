import sqlite3

class DatabaseSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseSingleton, cls).__new__(cls)
            cls._instance.connection = sqlite3.connect('produtos.db', check_same_thread=False)
            cls._instance.create_table()
        return cls._instance

    def create_table(self):
        cursor = self.connection.cursor()
        # Cria tabela de produtos se não existir
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                quantidade INTEGER NOT NULL
            )
        ''')
        # Inserindo dados iniciais de teste se a tabela estiver vazia
        cursor.execute('SELECT count(*) FROM produtos')
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO produtos (nome, preco, quantidade) VALUES ('Notebook', 3500.00, 10)")
            cursor.execute("INSERT INTO produtos (nome, preco, quantidade) VALUES ('Mouse', 50.00, 5)")
            self.connection.commit()
        self.connection.commit()

    def get_connection(self):
        return self.connection