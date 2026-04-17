# StudyFlow API - Back-end

## 📌 Descrição do Projeto
O StudyFlow é uma API desenvolvida em Python com Flask que permite gerenciar tarefas de estudo. 
A aplicação possibilita cadastrar, listar, buscar, atualizar, concluir e excluir tarefas.

A API segue o padrão REST e utiliza SQLite como banco de dados.

---

## 🚀 Tecnologias Utilizadas
- Python
- Flask
- SQLite
- Flasgger (Swagger)
- Flask-CORS

---

## ⚙️ Instalação

### 1. Clone o repositório
git clone https://github.com/seu-usuario/mvp-backend

### 2. Acesse a pasta
cd mvp-backend

### 3. Crie o ambiente virtual
python -m venv venv

### 4. Ative o ambiente virtual

Windows:
venv\Scripts\activate

Linux/Mac:
source venv/bin/activate

### 5. Instale as dependências
pip install -r requirements.txt

---

## ▶️ Como executar

Execute o comando:

python app.py

A API estará disponível em:
http://127.0.0.1:5000

---

## 📖 Documentação da API (Swagger)

Acesse:
http://127.0.0.1:5000/apidocs/

---

## 🔗 Rotas da API

### POST /tasks
Cadastra uma nova tarefa

### GET /tasks
Lista todas as tarefas

### GET /tasks/{id}
Busca uma tarefa pelo ID

### PUT /tasks/{id}
Atualiza uma tarefa

### PATCH /tasks/{id}/complete
Marca uma tarefa como concluída

### DELETE /tasks/{id}
Remove uma tarefa

---

## 🗄️ Banco de Dados

O banco utilizado é o SQLite.

Tabela:
tasks

Campos:
- id
- title
- description
- due_date
- priority
- status

---

## 📌 Observações
- O banco de dados é criado automaticamente ao iniciar a aplicação.
- A API segue o padrão REST.
- Todas as rotas retornam dados em formato JSON.

---

## 👨‍💻 Autor
Julio Oliveira
