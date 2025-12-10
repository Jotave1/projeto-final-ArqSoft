# Projeto Final - Arquitetura de Software (Microsserviços)

Este repositório contém a implementação do trabalho final da disciplina, simulando um sistema de E-commerce com arquitetura de microsserviços.

O projeto consiste em dois serviços independentes que se comunicam via HTTP:
1.  **Serviço de Produtos (Estoque):** Gerencia o catálogo e a quantidade de itens.
2.  **Serviço de Pedidos (Vendas):** Recebe compras e solicita baixa no estoque.

## 🛠 Tecnologias
* **Linguagem:** Python 3
* **Framework:** Flask
* **Banco de Dados:** SQLite (arquivos `.db` locais, sem necessidade de instalação)
* **Comunicação:** REST (Biblioteca `requests`)

## 🏛 Decisões Arquiteturais (Requisitos)
Para atender ao enunciado do projeto, implementamos:

* **Arquitetura em Camadas:** Código separado em `Controllers` (Rotas), `Services` (Regra de Negócio) e `Repositories` (Banco de Dados).
* **Isolamento:** Cada microsserviço tem seu próprio banco de dados e roda em uma porta diferente.
* **SOLID:** Aplicação do **SRP (Princípio da Responsabilidade Única)** na separação das classes.
* **Padrão de Projeto:** Uso de **Singleton** na conexão com o banco de dados (`database.py`) para evitar múltiplas instâncias desnecessárias.

---

## Como Rodar

### 1. Instalar dependências
Na raiz do projeto, instale as libs necessárias:
```bash
pip install flask requests
```

### 2. Iniciar os Serviços
Você precisará de dois terminais abertos.

Terminal 1 - Serviço de Produtos (Porta 5001):
```bash
cd servico_produtos
python app.py
```
Terminal 2 - Serviço de Pedidos (Porta 5002):
```bash
cd servico_pedidos
python app.py
```
## Como Testar

Com os dois serviços rodando, você pode simular uma compra enviando uma requisição POST para o serviço de pedidos.

Exemplo via PowerShell:
```PowerShell
Invoke-RestMethod -Method Post -Uri "[http://127.0.0.1:5002/pedidos](http://127.0.0.1:5002/pedidos)" -Body '{"produto_id": 1, "quantidade": 1}' -ContentType "application/json"
```

Comportamento Esperado:

1. O Serviço de Pedidos recebe a requisição.
2. Ele consulta o Serviço de Produtos (sincronamente).
3. Se houver estoque, a venda é concluída e o estoque é reduzido.
4. Se não houver estoque, retorna erro e a venda não é salva.

## Integrantes
* João Victor
* Matheus Santos
