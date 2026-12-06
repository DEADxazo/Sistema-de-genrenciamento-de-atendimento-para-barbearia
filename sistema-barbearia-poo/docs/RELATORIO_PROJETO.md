# Relatório — Projeto Computacional II
## Sistema de Gerenciamento de Atendimento para Barbearia (BarberPoo)

### 1. Descrição
O BarberPoo é uma aplicação desktop em Python para apoiar a rotina de uma barbearia. Permite cadastrar clientes, barbeiros e serviços, registrar agendamentos e acompanhar a situação dos atendimentos. Os registros são armazenados em SQLite e permanecem disponíveis após o fechamento do programa.

### 2. Justificativa
O controle manual de cadastros e horários pode provocar perda de informações, conflitos de agenda e dificuldade de consulta. O sistema centraliza os dados e facilita o acompanhamento dos atendimentos.

### 3. Objetivo
Desenvolver uma aplicação de gerenciamento de atendimentos aplicando Programação Orientada a Objetos, interface gráfica e persistência de dados.

### 4. Funcionalidades
- Cadastro e listagem de clientes, incluindo indicador VIP.
- Cadastro e listagem de barbeiros e especialidades.
- Cadastro e consulta de serviços, preços e duração.
- Criação de agendamentos associados a cliente, barbeiro e serviço.
- Verificação de sobreposição de horários do mesmo barbeiro, considerando a duração de cada serviço.
- Alteração de status para Agendado, Concluído ou Cancelado.
- Armazenamento persistente em banco SQLite.

### 5. Temas de POO
- **Abstração:** Pessoa é uma classe abstrata com o método exibir_dados().
- **Herança:** Cliente e Barbeiro herdam de Pessoa.
- **Encapsulamento:** nome e telefone ficam em atributos protegidos e são acessados por propriedades.
- **Polimorfismo:** Cliente e Barbeiro implementam suas próprias versões de exibir_dados().
- **Associação:** Agendamento relaciona Cliente, Barbeiro e Serviço.
- **Modularização:** modelos, banco de dados e interface são separados em módulos.

### 6. Tecnologias e bibliotecas
Python 3, Tkinter/ttk para interface gráfica, SQLite3 para persistência, datetime para datas, abc para abstração e dataclasses para estruturar entidades. Não há dependências externas obrigatórias; Tkinter deve estar disponível na instalação do Python.

### 7. Banco de dados
O arquivo barbearia.db é criado automaticamente na primeira execução. As tabelas são:
- clientes: nome, telefone e fidelidade;
- barbeiros: nome, telefone e especialidade;
- servicos: descrição, preço e duração;
- agendamentos: referências a cliente, barbeiro e serviço, data/hora e status.
As chaves estrangeiras mantêm a integridade dos relacionamentos.

### 8. Diagrama de classes
Consultar [o diagrama de classes](../../docs/diagrama_de_classes.svg). O diagrama representa Pessoa, Cliente, Barbeiro, Servico e Agendamento, incluindo herança e associações.

### 9. Repositório
https://github.com/DEADxazo/Sistema-de-genrenciamento-de-atendimento-para-barbearia

### 10. Distribuição das tarefas

A divisão abaixo é uma proposta de organização do trabalho do grupo e deve ser confirmada pelos integrantes conforme as atividades efetivamente realizadas.

- **Samuel Machado:** coordenação e integração do projeto, organização dos módulos e revisão geral.
- **Italo Santana:** desenvolvimento e revisão das funcionalidades de cadastro e gerenciamento de clientes, barbeiros e serviços.
- **Emanuel de Jesus:** apoio na implementação e validação dos agendamentos, banco de dados, documentação e preparação da apresentação.

Todos os integrantes devem participar da validação final do sistema e da apresentação, conhecendo as principais decisões e funcionalidades do projeto.
### 11. Evidências
Inserir capturas de tela reais da aplicação em execução: tela inicial, cadastro de cliente e barbeiro, serviços, criação de agendamento, alteração de status e persistência após fechar e reabrir o sistema. Não utilizar imagens ilustrativas como se fossem testes reais.

### 12. Como executar
1. Instale Python 3 com suporte ao Tkinter.
2. Abra o terminal na pasta sistema-barbearia-poo.
3. Execute: python src/main.py
4. O banco barbearia.db será criado automaticamente.

### 13. Considerações finais
A versão aprimora o sistema inicial de terminal com interface gráfica e persistência SQLite, preservando os conceitos centrais de POO. A pasta `tests/` contém testes automatizados da camada de persistência. Antes da apresentação, o grupo deve executar `python -m unittest discover -s tests -v`, registrar evidências reais da interface e completar a distribuição das tarefas.
