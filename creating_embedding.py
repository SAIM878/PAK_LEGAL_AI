from dotenv import load_dotenv
import os
from langchain_community.document_loaders import  Docx2txtLoader
from langchain_community.document_loaders.word_document import Docx2txtLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings.sentence_transformer import SentenceTransformerEmbeddings
from langchain_chroma import Chroma
from langchain.embeddings import SentenceTransformerEmbeddings

docx_loader = Docx2txtLoader("pakistan-constitution.docx")
documents = docx_loader.load()

chunk_size =  300
chunk_overlap = 200

text_splitter = CharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    length_function=len,
    separator="Article;"
)

splits = text_splitter.split_documents(documents)

for split in splits:
    if not split.page_content.startswith("Article;"):
        split.page_content = "Article;" + split.page_content

print(len(splits))



embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
document_embeddings = embedding_function.embed_documents([split.page_content for split in splits])

collection_name = 'my_collection'
vectorstore = Chroma.from_documents(collection_name = collection_name,documents=splits,embedding=embedding_function,persist_directory='./db')
#vectorstore.persist()

print("Vector Database Created and saved")