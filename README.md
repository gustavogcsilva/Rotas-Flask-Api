# Exercícios de Rotas: Flask API & Postman 🚀

Este repositório foi criado para fins didáticos e práticos, reunindo uma série de exercícios focados na criação de rotas com **Python (Flask)** e no teste dessas requisições utilizando o **Postman**. 

O objetivo principal é exercitar o mapeamento de endpoints, manipulação de diferentes verbos HTTP (GET, POST, PUT, DELETE), recebimento de parâmetros (via URL e JSON) e o envio de respostas estruturadas em formato JSON.

---

## 📚 Conceitos Praticados

Durante a execução destes exercícios, são abordados os seguintes tópicos:
* **Métodos HTTP:** * `GET` (Leitura de dados)
  * `POST` (Criação de novos registros)
  * `PUT` (Atualização de dados existentes)
  * `DELETE` (Remoção de registros)
* **Passagem de Parâmetros:**
  * **Path Parameters (Variáveis na URL):** Ex: `/usuarios/<int:id>`
  * **Query Parameters (Filtros de busca):** Ex: `/usuarios?tipo=admin`
  * **Request Body (JSON):** Envio de payloads estruturados no corpo da requisição.
* **Respostas da API:** Retorno de dados formatados em JSON e códigos de status HTTP corretos (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`).

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** [Python 3](https://www.python.org/)
* **Microframework:** [Flask](https://flask.palletsprojects.com/)
* **Ferramenta de Testes:** [Postman](https://www.postman.com/)

---

## 📁 Estrutura de Exercícios Sugerida

O projeto está organizado para cobrir os seguintes cenários de criação de rotas:

1. **Rota Simples (GET):** Retornar uma mensagem de boas-vindas.
2. **Rota com Parâmetro de URL (GET):** Receber um ID de produto e retornar os detalhes desse produto.
3. **Rota de Criação (POST):** Receber um JSON contendo dados de um novo livro (Título, Autor, Ano) e simular sua inserção, retornando o objeto criado e status `201`.
4. **Rota de Atualização (PUT):** Receber um ID e dados atualizados de um filme via JSON, aplicando as modificações.
5. **Rota de Exclusão (DELETE):** Receber o ID de um usuário ou registro e confirmar sua exclusão da base de dados.

---

## 🚀 Como Executar o Projeto Localmente

### 1. Clonar o Repositório
```bash
git clone [https://github.com/gustavogcsilva/exercicios-flask-postman.git](https://github.com/gustavogcsilva/exercicios-flask-postman.git)
cd exercicios-flask-postman
