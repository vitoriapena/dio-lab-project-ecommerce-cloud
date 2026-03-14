# E-Commerce Cloud Lab Project

Este projeto é uma aplicação simples de Cadastro de Produtos desenvolvida para demonstrar a integração de uma aplicação Python (Streamlit) com serviços de nuvem da Azure (Blob Storage e SQL Server).

## 🚀 Funcionalidades

- **Cadastro de Produtos**: Interface amigável para inserir nome, preço e descrição.
- **Upload de Imagens**: As imagens dos produtos são enviadas automaticamente para o **Azure Blob Storage**.
- **Persistência de Dados**: Os detalhes do produto e o link da imagem são salvos em um banco de dados **Azure SQL Server**.
- **Listagem de Produtos**: Visualização rápida dos produtos já cadastrados no banco.

## 🛠️ Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/) (Interface Web)
- [Azure Blob Storage](https://azure.microsoft.com/services/storage/blobs/) (Armazenamento de imagens)
- [Azure SQL Database](https://azure.microsoft.com/services/sql-database/) (Banco de dados relacional)
- [PyMSSQL](https://pymssql.org/) (Driver de conexão SQL)

## 📋 Pré-requisitos

Antes de começar, você precisará de:
1. Uma conta na Azure.
2. Um container no Blob Storage.
3. Uma instância do SQL Server com a tabela `Produtos` criada.

### SQL para criação da tabela:
```sql
CREATE TABLE Produtos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nome NVARCHAR(255),
    descricao NVARCHAR(MAX),
    preco DECIMAL(18,2),
    imagem_url NVARCHAR(255)
);
```

## ⚙️ Configuração

1. Clone o repositório.
2. Crie um arquivo `.env` na raiz do projeto com as seguintes chaves:
   ```env
   BLOB_CONNECTION_STRING="sua_connection_string"
   BLOB_CONTAINER_NAME="nome_do_container"
   BLOB_ACCOUNT_NAME="nome_da_conta_storage"
   
   SQL_SERVER_NAME="seu_servidor.database.windows.net"
   SQL_DATABASE_NAME="seu_banco"
   SQL_USERNAME="seu_usuario"
   SQL_PASSWORD="sua_senha"
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃‍♂️ Como Executar

Execute o comando abaixo no terminal:
```bash
streamlit run main.py
```

---
Projeto desenvolvido como parte de um laboratório de E-commerce na nuvem.
