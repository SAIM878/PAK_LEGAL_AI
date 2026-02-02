from langchain_chroma import Chroma
from langchain_community.embeddings.sentence_transformer import SentenceTransformerEmbeddings
import warnings
from langchain_core.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os
from langchain_groq import ChatGroq
warnings.filterwarnings("ignore")

def doc2str(docs):
  return "\n\n".join([doc.page_content for doc in docs])

def Process_Rag(query_text):
  collection_name = "my_collection"
  persist_directory = "db"
  embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

  vectorstore = Chroma(collection_name=collection_name, persist_directory=persist_directory, embedding_function=embedding_function)
  print("Vector Database loaded successfully")

  #results = vectorstore.similarity_search(query_text, k=3)

  #for result in results:
  #    print("Document:", result.page_content)

  retriver = vectorstore.as_retriever(search_kwargs={"k":5})
  retriver.get_relevant_documents(query_text)

  template = """Answer the question based on the following context, provide article number in small heading,and act like you are just explaining answer:
  {context}
  question: {question}"""
  prompt = ChatPromptTemplate.from_template(template)

  Groq = os.getenv("GROQ_API_KEY")
  llm = ChatGroq(model="mixtral-8x7b-32768",temperature=0,max_tokens=None)
  rag_chain = (
      {"context": retriver | doc2str, "question": RunnablePassthrough()}
      | prompt
      | llm
      | StrOutputParser()
  )
  question = query_text
  response = rag_chain.invoke(question)
  return response
def get_response(query):
  text = query
  reponse = Process_Rag(text)
  return reponse
def main():
  question = str(input("Please enter the text :"))
  response = get_response(question)
  print(f"Question: {question}")
  print(f"Answer: {response}")
if __name__=="__main__":
  main()