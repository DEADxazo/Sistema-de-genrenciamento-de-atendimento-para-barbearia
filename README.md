
<p align="center">
  <img src="./banner-barberpoo.png" width="100%" alt="Banner BarberPoo">
</p>

# 💈 BarberPoo
### Sistema de Gerenciamento de Atendimento para Barbearia

Aplicação desktop desenvolvida em **Python** para organizar a rotina de uma barbearia, centralizando o gerenciamento de clientes, barbeiros, serviços e agendamentos em uma interface gráfica simples e objetiva.

<p align="center">
  <strong>Projeto acadêmico • Programação Orientada a Objetos • CEUB</strong>
</p>

---

## Visão geral

O BarberPoo foi desenvolvido para facilitar o controle dos atendimentos de uma barbearia. O sistema permite cadastrar informações, criar e acompanhar agendamentos e armazenar os dados localmente em um banco SQLite.

## Funcionalidades

- **Clientes:** cadastro e consulta de clientes.
- **Barbeiros:** cadastro e consulta de profissionais.
- **Serviços:** gerenciamento dos serviços oferecidos e suas durações.
- **Agendamentos:** criação e consulta de atendimentos.
- **Validação de horários:** impede agendamentos inválidos ou sobrepostos para o mesmo barbeiro, considerando a duração do serviço.
- **Status do atendimento:** acompanhamento dos estados Agendado, Concluído e Cancelado.
- **Persistência local:** armazenamento dos dados em banco SQLite.
- **Interface gráfica:** telas desenvolvidas com Tkinter e ttk.

## Tecnologias

| Tecnologia | Utilização |
|---|---|
| Python 3 | Linguagem principal |
| Tkinter / ttk | Interface gráfica |
| SQLite3 | Banco de dados local |
| unittest | Testes automatizados |
| GitHub Actions | Execução automática dos testes e geração do executável |
| PyInstaller | Empacotamento para Windows |

O projeto utiliza recursos da biblioteca padrão do Python. Para executar o código-fonte, é necessário ter Python com suporte ao Tkinter.

## Organização do projeto

```text
.
├── .github/
│   └── workflows/
│       ├── testes.yml
│       └── gerar-executavel.yml
├── sistema-barbearia-poo/
│   ├── src/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── database.py
│   │   ├── interface.py
│   │   ├── codigo fonte 1.py
│   │   └── codigo fonte 2.py
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_database.py
│   ├── docs/
│   │   ├── diagrama_de_classes.svg
│   │   ├── RELATORIO_PROJETO.md
│   │   └── Relatorio_Projeto_BarberPoo.pdf
│   ├── ABRIR SISTEMA.bat
│   └── requirements.txt
└── README.md
```

Os arquivos de código-fonte originais foram preservados. A versão modularizada e atualizada do sistema está organizada na pasta `src/` e é iniciada por `main.py`.

## Como executar

### Opção 1 — Abrir pelo arquivo BAT (Windows)

1. Baixe o repositório e extraia o arquivo ZIP.
2. Abra a pasta `sistema-barbearia-poo`.
3. Dê dois cliques em **ABRIR SISTEMA.bat**.

Essa opção requer Python instalado e disponível pelo comando `py`.

### Opção 2 — Executar pelo terminal

Na pasta `sistema-barbearia-poo`, execute:

```bash
python src/main.py
```

O banco de dados `barbearia.db` é criado automaticamente na pasta do projeto na primeira execução.

### Executável para Windows

O projeto possui um fluxo do GitHub Actions que empacota a aplicação em um executável `.exe` usando PyInstaller. O arquivo gerado pode ser obtido na seção **Actions**, abrindo uma execução concluída do fluxo **Gerar executavel Windows** e baixando o artefato `Sistema-da-Barbearia-Windows`.

O executável é destinado ao Windows e não exige uma instalação separada do Python. O Windows pode exibir avisos de segurança para executáveis sem assinatura digital. Baixe e execute somente uma versão obtida deste repositório.

## Testes automatizados

Os testes verificam regras importantes do sistema, incluindo:

- criação de agendamento válido;
- rejeição de data e hora inválidas;
- rejeição de status inválido;
- prevenção de sobreposição de horários;
- permissão para horários consecutivos sem conflito;
- independência de horários entre barbeiros diferentes;
- tratamento de agendamentos cancelados.

Para executar os testes manualmente, entre na pasta `sistema-barbearia-poo` e rode:

```bash
python -m unittest discover -s tests -v
```

Os testes utilizam um banco SQLite temporário, sem alterar os dados reais da aplicação. A integração contínua também executa essa suíte automaticamente pelo GitHub Actions.

## Estrutura e conceitos de POO

A implementação foi organizada em módulos para separar responsabilidades:

- `models.py`: classes e regras relacionadas às entidades do sistema.
- `database.py`: conexão, persistência e operações com SQLite.
- `interface.py`: componentes e telas da interface gráfica.
- `main.py`: ponto de entrada da aplicação.

O projeto aplica conceitos de **Programação Orientada a Objetos**, como abstração, encapsulamento, herança, polimorfismo e associação entre objetos.

## Documentação

- [Relatório do projeto (Markdown)](sistema-barbearia-poo/docs/RELATORIO_PROJETO.md)
- [Diagrama de classes (SVG)](sistema-barbearia-poo/docs/diagrama_de_classes.svg)
- [Relatório acadêmico (PDF)](sistema-barbearia-poo/docs/Relatorio_Projeto_BarberPoo.pdf)

> **Observação acadêmica:** a distribuição de tarefas e as evidências do relatório devem refletir o trabalho efetivamente realizado pelos integrantes do grupo.

## Equipe

Projeto acadêmico desenvolvido em grupo no CEUB. Consulte o relatório do projeto para os integrantes e demais informações acadêmicas.

## Repositório

[github.com/DEADxazo/Sistema-de-genrenciamento-de-atendimento-para-barbearia](https://github.com/DEADxazo/Sistema-de-genrenciamento-de-atendimento-para-barbearia)

---

<p align="center">
  Desenvolvido como projeto acadêmico de Programação Orientada a Objetos.
</p>
