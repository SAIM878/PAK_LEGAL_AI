from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain.output_parsers import PydanticOutputParser
from sentence_transformers import SentenceTransformer
import os
import faiss
import re
import numpy as np
from lm import get_query_llm, get_answer_llm

q_llm = get_query_llm()
a_llm = get_answer_llm()

similar_words = [
    "explain", "elaborate", "describe", "clarify", "detail", "break down", "simplify", "outline",
    "demonstrate", "illustrate", "interpret", "expand on", "go over", "walk through", "define",
    "unpack", "decode", "shed light on", "analyze", "discuss", "make clear", "reveal", "disclose",
    "comment on", "talk about", "lay out", "spell out", "express", "delve into", "explore",
    "enlighten", "present", "review", "report", "state", "point out", "inform", "highlight"
]

def is_explanation_query(query):
    return not any(word in query.lower() for word in similar_words)

def retrieve_relevant_chunks(query,index,chunks,top_k=5):
  flag = False
  sub_str = "section"
  numbers = re.findall(r'\d+', query)
  if sub_str in query.lower() and numbers:
    article_number = str(re.findall('\d+',query)[0])
    print("Section Number : ",article_number)
    for i,chunk in enumerate(chunks):
      if chunk.lower().startswith(f"section:{article_number}"):
        flag = is_explanation_query(query)
        return [chunk],flag

  model = SentenceTransformer("all-MiniLM-L6-v2")
  query_embedding = model.encode([query])
  distances , indices = index.search(query_embedding,top_k)
  relevant_chunks = [chunks[i] for i in indices[0]]
  return relevant_chunks,flag


def load_embeddings_and_index(save_dir="criminal_codes_of_pakistan"):
  embedding = np.load(os.path.join(save_dir,"embeddings.npy"))
  index = faiss.read_index(os.path.join(save_dir,"index.faiss"))
  with open(os.path.join(save_dir,"chunks.txt"),"r",encoding="utf-8") as f:
    chunks = [line.strip() for line in f.readlines()]

  return embedding,index,chunks

def save_embeddings_and_index(embeddings,index,chunks,save_dir = "criminal_Codes"):
  if not os.path.exists(save_dir):
    os.makedirs(save_dir)
    np.save(os.path.join(save_dir,"embeddings.npy"),embeddings)
    faiss.write_index(index,os.path.join(save_dir,"index.faiss"))

    with open(os.path.join(save_dir,"chunks.txt"),"w",encoding="utf-8") as f:
      for chunk in chunks:
        f.write(chunk + "\n")


save_dir = 'criminal_codes_of_pakistan'
embeddings, index, chunks = load_embeddings_and_index(save_dir)

refine_prompt_template = ChatPromptTemplate([
    ('system', 'You are a helpful legal assistant. just check spelling mistake. Do not expand or explain them. just return the refine query if there is number dont convert into alphabets Retuen only query'),
    ('human','{query}')
])

refine_chain = LLMChain(llm=a_llm,prompt=refine_prompt_template)


class LegalResponse(BaseModel):
    answer: str = Field(..., description="The assistant's answer to the user's query")
    is_relevant: bool = Field(..., description="True if the query is relevant to the Constitution of Pakistan, otherwise False")
    section_number: str = Field(..., description="Mentioned section number if available, else empty string")

parser = PydanticOutputParser(pydantic_object=LegalResponse)

answer_prompt_template = ChatPromptTemplate.from_messages([
    ("system",
     "You are a legal assistant with expertise in the Code of Criminal Procedure (CrPC) of Pakistan. "
     "Your task is to provide the exact wording from the given context."),
     
    ("human",
     "User Query: {query}\n\n"
     "Instructions:\n"
     "1. Return the exact wording from the Code of Criminal Procedure (CrPC) of Pakistan.\n"
     "2. If a specific section is referenced (e.g., Section 154, Section 497(2)), provide its full and precise text.\n"
     "3. Indicate whether the query is related to the CrPC of Pakistan (Yes/No).\n"
     "4. Extract and return the section number if it is mentioned, including sub-sections or clauses like (1), (2), or (1)(a).\n\n"
     "Context:\n{context}\n\n"
     "{format_instructions}\n")
])



answer_chain_article = LLMChain(llm=a_llm, prompt=answer_prompt_template, output_parser=parser)

explanation_prompt_template = ChatPromptTemplate.from_messages([
    ("system", 
     "You are a legal expert assistant with deep knowledge of the Code of Criminal Procedure (CrPC) of Pakistan. "
     "Your task is to provide clear, in-depth explanations strictly based on the CrPC text. "
     "Do not refer to real-world examples, court cases, or interpretations beyond the CrPC itself."),
     
    ("human",
     "User Query: {query}\n\n"
     "Based on the provided context, follow these steps:\n\n"
     "1. Provide a comprehensive and detailed explanation strictly based on the Code of Criminal Procedure (CrPC) of Pakistan.\n"
     "2. If the query refers to any law, section, clause, or provision that is passed, explain it thoroughly — "
     "including what it means, how it is structured, and how it functions within the CrPC.\n"
     "3. Avoid using any real-world references, court rulings, or practical examples.\n"
     "4. Indicate whether the query is relevant to the CrPC of Pakistan (True/False).\n"
     "5. Extract and return the section number if any is mentioned in the query.\n\n"
     "Context:\n{context}\n\n"
     "{format_instructions}\n\n")
])

answer_chain_explanation = LLMChain(llm=a_llm, prompt=explanation_prompt_template, output_parser=parser)




def get_criminial_code_response(query):
    refined_query = refine_chain.run(query=query)
    print("\nRefined Query:", refined_query)

    relevant_chunks,flag = retrieve_relevant_chunks(refined_query, index, chunks, top_k=5)
    print("\nTop Relevant Chunks:")
    for i, chunk in enumerate(relevant_chunks, 1):
        print(f"\nChunk {i}:")
        print("-" * 50)
        print(chunk)

    context = "\n\n".join(relevant_chunks)
    if flag==True:
        print('okokokokokokokokokokok')
        response = answer_chain_article.run(query=refined_query,context=context,format_instructions=parser.get_format_instructions())
    else:
        print('nononononononononono')
        response = answer_chain_explanation.run(query=refined_query,context=context,format_instructions=parser.get_format_instructions())


    return {
        "answer": response.answer,
        "is_relevant": response.is_relevant,
        "section_number": response.section_number
    }