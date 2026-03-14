import streamlit as st
from azure.storage.blob import BlobServiceClient
import os
import pymssql
import uuid
from dotenv import load_dotenv

load_dotenv()

# Configurações do Azure Blob Storage
blobConnectionString = os.getenv("BLOB_CONNECTION_STRING")
blobContainerName = os.getenv("BLOB_CONTAINER_NAME")
blobAccountName = os.getenv("BLOB_ACCOUNT_NAME")

# Configurações do SQL Server
sqlServerName = os.getenv("SQL_SERVER_NAME")
sqlDatabaseName = os.getenv("SQL_DATABASE_NAME")
sqlUsername = os.getenv("SQL_USERNAME")
sqlPassword = os.getenv("SQL_PASSWORD")

st.title("Cadastro de Produtos")

product_name = st.text_input("Nome do Produto")
product_price = st.number_input("Preço do Produto", min_value=0.0, format="%.2f")
product_description = st.text_area("Descrição do Produto")
product_image = st.file_uploader("Imagem do Produto", type=["png", "jpg", "jpeg"])

def upload_blob_storage(file):
    try:
        blob_service_client = BlobServiceClient.from_connection_string(blobConnectionString)
        blob_name = str(uuid.uuid4()) + os.path.splitext(file.name)[1]
        blob_client = blob_service_client.get_blob_client(container=blobContainerName, blob=blob_name)
        blob_client.upload_blob(file.read(), overwrite=True)
        image_url = f"https://{blobAccountName}.blob.core.windows.net/{blobContainerName}/{blob_name}"
        return image_url
    except Exception as e:
        st.error(f"Erro ao salvar imagem: {str(e)}")
        return None

def insert_product(product_name, product_price, product_description, image_url):
    try:
        conn = pymssql.connect(server=sqlServerName, user=sqlUsername, password=sqlPassword, database=sqlDatabaseName)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Produtos (nome, preco, descricao, imagem_url) VALUES (%s, %s, %s, %s)", (product_name, product_price, product_description, image_url))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Erro ao salvar produto: {str(e)}")
        return False

if st.button('Salvar Produto'):
    if product_name and product_price and product_description and product_image:
        try:
            # Upload da imagem para o Azure Blob Storage
            image_url = upload_blob_storage(product_image)
            
            if image_url:
                # Inserir os dados no SQL Server
                if insert_product(product_name, product_price, product_description, image_url):
                    st.success("Produto salvo com sucesso!")
            else:
                st.error("Falha ao carregar a imagem. O produto não foi salvo.")
            
        except Exception as e:
            st.error(f"Erro ao salvar produto: {str(e)}")
    else:
        st.warning("Preencha todos os campos")

st.header("Produtos Cadastrados")

if st.button('Listar Produtos'):
    try:
        # Conectar ao SQL Server
        conn = pymssql.connect(server=sqlServerName, user=sqlUsername, password=sqlPassword, database=sqlDatabaseName)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Produtos")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        # Exibir os produtos
        for row in rows:
            st.write(f"Nome: {row[1]}")
            st.write(f"Preço: {row[2]}")
            st.write(f"Descrição: {row[3]}")
            st.write(f"Imagem: {row[4]}")
            st.write("---")
    except Exception as e:
        st.error(f"Erro ao listar produtos: {str(e)}")