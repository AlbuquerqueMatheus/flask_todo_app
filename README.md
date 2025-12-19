# Lista de Tarefas com Flask

Aplicação web simples desenvolvida em Python e Flask para gerenciamento básico de tarefas em memória. Cada usuário autenticado pode criar, visualizar, concluir, editar e remover tarefas.

## Funcionalidades

- Cadastro de usuário simples com autenticação por sessão (login/logout).
- Criação de novas tarefas.
- Listagem de todas as tarefas do usuário autenticado.
- Marcação de tarefas como concluídas ou reabertas.
- Edição da descrição de tarefas existentes.
- Remoção de tarefas.
- Interface HTML com templates Jinja2 e folha de estilo única em `static/style.css`.

## Tecnologias

- Python 3
- Flask
- HTML + Jinja2
- CSS (arquivos estáticos do Flask)

## Estrutura do projeto

flask_todo_app/
├─ app.py
├─ requirements.txt
├─ static/
│  └─ style.css
└─ templates/
   ├─ index.html
   ├─ login.html
   └─ editar.html

## Como executar

1. Criar e ativar o ambiente virtual (Windows PowerShell):

   python -m venv venv
   .\venv\Scripts\Activate.ps1

   Ou no CMD:

   python -m venv venv
   venv\Scripts\activate.bat


2. Instalar as dependências:

   pip install -r requirements.txt
   

3. Executar a aplicação:
   
   python app.py
   

Usuário padrão para login: `admin`  
Senha padrão: `1234`.