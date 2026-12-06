import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from database import BancoDados


class TestAgendamentos(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db = BancoDados(Path(self.temp_dir.name) / "teste.db")
        self.db.cadastrar_cliente("Cliente Um", "61999990000", False)
        self.db.cadastrar_cliente("Cliente Dois", "61999990001", False)
        self.db.cadastrar_barbeiro("Barbeiro A", "61988880000", "Corte")
        self.db.cadastrar_barbeiro("Barbeiro B", "61988880001", "Barba")
        self.clientes = self.db.listar("clientes")
        self.barbeiros = self.db.listar("barbeiros")
        self.db.cadastrar_servico("Servico 60 min", 60, 60)
        self.db.cadastrar_servico("Servico 30 min", 30, 30)
        self.db.cadastrar_servico("Servico 15 min", 20, 15)
        self.servicos = {r["descricao"]: r["id"] for r in self.db.listar("servicos")}

    def tearDown(self):
        self.temp_dir.cleanup()

    def agendar(self, horario, servico="Servico 60 min", barbeiro=0, cliente=0):
        self.db.criar_agendamento(
            self.clientes[cliente]["id"],
            self.barbeiros[barbeiro]["id"],
            self.servicos[servico],
            horario,
        )

    def test_cria_agendamento_valido(self):
        self.agendar("2030-05-10 09:00")
        self.assertEqual(len(self.db.listar_agendamentos()), 1)

    def test_impede_sobreposicao_parcial(self):
        self.agendar("2030-05-10 09:00")
        with self.assertRaisesRegex(ValueError, "sobreposição"):
            self.agendar("2030-05-10 09:45", "Servico 30 min")

    def test_impede_novo_agendamento_que_comeca_antes_e_sobrepoe(self):
        self.agendar("2030-05-10 09:30", "Servico 30 min")
        with self.assertRaises(ValueError):
            self.agendar("2030-05-10 09:00", "Servico 60 min")

    def test_permite_horarios_consecutivos_sem_sobreposicao(self):
        self.agendar("2030-05-10 09:00", "Servico 60 min")
        self.agendar("2030-05-10 10:00", "Servico 30 min")
        self.assertEqual(len(self.db.listar_agendamentos()), 2)

    def test_permite_mesmo_horario_para_outro_barbeiro(self):
        self.agendar("2030-05-10 09:00")
        self.agendar("2030-05-10 09:00", barbeiro=1)
        self.assertEqual(len(self.db.listar_agendamentos()), 2)

    def test_cancelado_nao_bloqueia_horario(self):
        self.agendar("2030-05-10 09:00")
        agendamento_id = self.db.listar_agendamentos()[0]["id"]
        self.db.atualizar_status(agendamento_id, "Cancelado")
        self.agendar("2030-05-10 09:00", "Servico 30 min")
        self.assertEqual(len(self.db.listar_agendamentos()), 2)

    def test_rejeita_data_hora_invalida(self):
        with self.assertRaisesRegex(ValueError, "Data e hora inválidas"):
            self.agendar("10/05/2030 09:00")

    def test_rejeita_status_invalido(self):
        with self.assertRaisesRegex(ValueError, "Status inválido"):
            self.db.atualizar_status(1, "Em andamento")


if __name__ == "__main__":
    unittest.main()
