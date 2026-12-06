# BarberPoo — Sistema de Gerenciamento de Atendimento para Barbearia

Aplicação desktop acadêmica desenvolvida em **Python** para organizar clientes, barbeiros, serviços e agendamentos.

## Funcionalidades
- Cadastro e consulta de clientes e barbeiros.
- Cadastro e consulta de serviços.
- Agendamento com validação de data futura.
- Prevenção de sobreposição de horários para o mesmo barbeiro, considerando a duração do serviço.
- Acompanhamento de status: Agendado, Concluído e Cancelado.
- Persistência de dados com SQLite.
- Interface gráfica construída com Tkinter.

## Conceitos de POO
Abstração, herança, encapsulamento, polimorfismo e associação entre objetos.

## Tecnologias
Python 3, Tkinter/ttk, SQLite3 e datetime. Não são necessárias bibliotecas externas.

## Estrutura
```
sistema-barbearia-poo/
├── src/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── interface.py
│   ├── codigo fonte 1.py
│   └── codigo fonte 2.py
├── docs/
│   ├── Relatorio_Projeto_BarberPoo.pdf
│   └── RELATORIO_PROJETO.md
├── tests/\n│   └── test_database.py\n└── requirements.txt
```

Os dois arquivos de código-fonte originais foram mantidos para preservar o histórico do trabalho. A versão modular atualizada é iniciada por `src/main.py`.

## Como executar
1. Instale Python 3 com Tkinter.
2. Entre na pasta `sistema-barbearia-poo`.
3. Execute `python src/main.py`.
4. O arquivo `barbearia.db` será criado automaticamente.

## Testes automatizados\nExecute os testes a partir da pasta `sistema-barbearia-poo`:\n\n```bash\npython -m unittest discover -s tests -v\n```\n\nOs testes usam um banco SQLite temporário e não alteram os dados reais da aplicação.\n\n## Diagrama de classes
Veja [docs/diagrama_de_classes.svg](docs/diagrama_de_classes.svg).

## Documentação acadêmica
Consulte [o relatório acadêmico](sistema-barbearia-poo/docs/RELATORIO_PROJETO.md). A distribuição de tarefas e as evidências devem ser preenchidas com informações reais do grupo.

## Repositório
https://github.com/DEADxazo/Sistema-de-genrenciamento-de-atendimento-para-barbearia
