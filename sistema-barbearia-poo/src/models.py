from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

class Pessoa(ABC):
    def __init__(self, nome: str, telefone: str):
        self._nome = nome.strip()
        self._telefone = telefone.strip()

    @property
    def nome(self): return self._nome

    @property
    def telefone(self): return self._telefone

    @abstractmethod
    def exibir_dados(self) -> str: pass

class Cliente(Pessoa):
    def __init__(self, nome, telefone, fidelidade=False):
        super().__init__(nome, telefone)
        self.fidelidade = bool(fidelidade)

    def exibir_dados(self):
        return f"Cliente: {self.nome} | Telefone: {self.telefone} | VIP: {'Sim' if self.fidelidade else 'Não'}"

class Barbeiro(Pessoa):
    def __init__(self, nome, telefone, especialidade):
        super().__init__(nome, telefone)
        self.especialidade = especialidade.strip()

    def exibir_dados(self):
        return f"Barbeiro: {self.nome} | Telefone: {self.telefone} | Especialidade: {self.especialidade}"

@dataclass
class Servico:
    descricao: str
    preco: float
    duracao_min: int

    def exibir_servico(self):
        return f"{self.descricao} - R$ {self.preco:.2f} ({self.duracao_min} min)"

@dataclass
class Agendamento:
    cliente: Cliente
    barbeiro: Barbeiro
    servico: Servico
    data_hora: datetime
    status: str = "Agendado"

    def resumo_atendimento(self):
        return f"{self.data_hora:%d/%m/%Y às %H:%M} | {self.cliente.nome} | {self.barbeiro.nome} | {self.servico.descricao} | {self.status}"
