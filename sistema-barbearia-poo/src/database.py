import sqlite3
import sys
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path

if getattr(sys, "frozen", False):
    # No executável, mantém o banco ao lado do .exe para preservar os dados.
    DB_PATH = Path(sys.executable).resolve().parent / "barbearia.db"
else:
    DB_PATH = Path(__file__).resolve().parent.parent / "barbearia.db"


class BancoDados:
    """Camada de persistência SQLite."""

    def __init__(self, caminho=DB_PATH):
        self.caminho = str(caminho)
        self.criar_tabelas()
        self.inserir_servicos_iniciais()

    @contextmanager
    def conectar(self):
        """Abre uma conexão SQLite e garante seu fechamento ao final."""
        con = sqlite3.connect(self.caminho)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        try:
            yield con
            con.commit()
        except Exception:
            con.rollback()
            raise
        finally:
            con.close()

    def criar_tabelas(self):
        with self.conectar() as con:
            con.executescript("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL, telefone TEXT NOT NULL,
                fidelidade INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE IF NOT EXISTS barbeiros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL, telefone TEXT NOT NULL,
                especialidade TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS servicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL UNIQUE,
                preco REAL NOT NULL CHECK(preco >= 0),
                duracao_min INTEGER NOT NULL CHECK(duracao_min > 0)
            );
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_id INTEGER NOT NULL REFERENCES clientes(id),
                barbeiro_id INTEGER NOT NULL REFERENCES barbeiros(id),
                servico_id INTEGER NOT NULL REFERENCES servicos(id),
                data_hora TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Agendado'
            );
            """)

    def inserir_servicos_iniciais(self):
        dados = [
            ("Corte de Cabelo", 45.0, 30),
            ("Barba", 35.0, 25),
            ("Corte + Barba", 70.0, 50),
        ]
        with self.conectar() as con:
            con.executemany(
                "INSERT OR IGNORE INTO servicos(descricao,preco,duracao_min) VALUES(?,?,?)",
                dados,
            )

    def listar(self, tabela):
        if tabela not in {"clientes", "barbeiros", "servicos"}:
            raise ValueError("Tabela inválida")
        ordem = "nome" if tabela != "servicos" else "descricao"
        with self.conectar() as con:
            return con.execute(
                f"SELECT * FROM {tabela} ORDER BY {ordem}"
            ).fetchall()

    def cadastrar_cliente(self, nome, telefone, vip):
        with self.conectar() as con:
            con.execute(
                "INSERT INTO clientes(nome,telefone,fidelidade) VALUES(?,?,?)",
                (nome, telefone, int(vip)),
            )

    def cadastrar_barbeiro(self, nome, telefone, especialidade):
        with self.conectar() as con:
            con.execute(
                "INSERT INTO barbeiros(nome,telefone,especialidade) VALUES(?,?,?)",
                (nome, telefone, especialidade),
            )

    def cadastrar_servico(self, descricao, preco, duracao):
        with self.conectar() as con:
            con.execute(
                "INSERT INTO servicos(descricao,preco,duracao_min) VALUES(?,?,?)",
                (descricao, preco, duracao),
            )

    def criar_agendamento(self, cliente_id, barbeiro_id, servico_id, data_hora):
        """Cria agendamento e impede sobreposição de atendimentos do barbeiro."""
        try:
            inicio_novo = datetime.strptime(data_hora, "%Y-%m-%d %H:%M")
        except (TypeError, ValueError) as erro:
            raise ValueError("Data e hora inválidas. Use AAAA-MM-DD HH:MM.") from erro

        with self.conectar() as con:
            servico = con.execute(
                "SELECT duracao_min FROM servicos WHERE id = ?", (servico_id,)
            ).fetchone()
            if servico is None:
                raise ValueError("Serviço não encontrado.")

            fim_novo = inicio_novo + timedelta(minutes=servico["duracao_min"])
            existentes = con.execute(
                """
                SELECT a.data_hora, s.duracao_min
                FROM agendamentos a
                JOIN servicos s ON s.id = a.servico_id
                WHERE a.barbeiro_id = ? AND a.status = 'Agendado'
                """,
                (barbeiro_id,),
            ).fetchall()

            for existente in existentes:
                inicio_existente = datetime.strptime(
                    existente["data_hora"], "%Y-%m-%d %H:%M"
                )
                fim_existente = inicio_existente + timedelta(
                    minutes=existente["duracao_min"]
                )
                if inicio_novo < fim_existente and inicio_existente < fim_novo:
                    raise ValueError(
                        "Este barbeiro já possui um atendimento nesse intervalo."
                    )

            con.execute(
                """
                INSERT INTO agendamentos(cliente_id,barbeiro_id,servico_id,data_hora)
                VALUES(?,?,?,?)
                """,
                (cliente_id, barbeiro_id, servico_id, data_hora),
            )

    def listar_agendamentos(self):
        with self.conectar() as con:
            return con.execute(
                """
                SELECT a.id,a.data_hora,a.status,c.nome AS cliente,
                       b.nome AS barbeiro,s.descricao AS servico
                FROM agendamentos a
                JOIN clientes c ON c.id=a.cliente_id
                JOIN barbeiros b ON b.id=a.barbeiro_id
                JOIN servicos s ON s.id=a.servico_id
                ORDER BY a.data_hora
                """
            ).fetchall()

    def atualizar_status(self, agendamento_id, status):
        if status not in {"Agendado", "Concluído", "Cancelado"}:
            raise ValueError("Status inválido")
        with self.conectar() as con:
            con.execute(
                "UPDATE agendamentos SET status=? WHERE id=?",
                (status, agendamento_id),
            )
