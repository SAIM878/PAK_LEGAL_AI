import warnings
warnings.filterwarnings("ignore")

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from constitution_py import get_legal_response
from criminal_code_of_pakistan import get_criminial_code_response
from labour_laws_py import get_labour_response
from panel_code import get_penal_code_response
from qanoon_e_shahdat import get_qanoon_e_shahdat_response
import random


app = Flask(__name__)
CORS(app)


# Query from user
def get_response(query,item):
    if item == 'Constitution of Pakistan':
        response = get_legal_response(query)
        #query = input("Enter your legal query: ")
        # print("\n📘 Answer:", response['answer'])
        # print("📌 Relevant:", response['is_relevant'])
        # print('Title',response['title'])
        # print("📄 Article Number:", response['article_number'])
        #return response['answer'] 
        if response['is_relevant'] == True:
            return f"*{response['title']}*\n\n**Article number: {response['article_number']}**\n\n{response['answer']}"
        else:
            
            not_relevant_responses = [
                "🤔 Hmm... your query doesn't seem relevant to legal topics.",
                "🚫 Sorry, I can't find anything related to your query.",
                "❌ This question appears to be outside the scope of legal assistance.",
                "📄 No matching legal information found for your query.",
                "🧐 That doesn’t seem like a legal question I can help with!"
            ]
            random_reply = random.choice(not_relevant_responses)
            ans=str(random_reply)

            return ans


    elif item == 'Pakistan Panel Code':
        response = get_penal_code_response(query)
        #query = input("Enter your legal query: ")
        print("\n📘 Answer:", response['answer'])
        print("📌 Relevant:", response['is_relevant'])
        print("📄 Section Number:", response['section_number'])
        return response['answer'] 
    elif item == 'Labour Laws':
        response = get_labour_response(query)
        #query = input("Enter your legal query: ")
        print("\n📘 Answer:", response['answer'])
        print("📌 Relevant:", response['is_relevant'])
        print("📄 Section Number:", response['section_number'])
        print("Document Name : ",response['document'])
        return response['answer'] 
    elif item == 'Code of Criminal Procedures':
        response = get_criminial_code_response(query)
        #query = input("Enter your legal query: ")
        print("\n📘 Answer:", response['answer'])
        print("📌 Relevant:", response['is_relevant'])
        print("📄 Section Number:", response['section_number'])
        return response['answer'] 
    elif item == 'Qanun-e-Shahadat Order':
        response = get_qanoon_e_shahdat_response(query)
        #query = input("Enter your legal query: ")
        print("\n📘 Answer:", response['answer'])
        print("📌 Relevant:", response['is_relevant'])
        print("📄 Article Number:", response['section_number'])
        return response['answer'] 
    else:
        return query

@app.route('/', methods=['GET'])
def home():
    return 'hello'

@app.route('/get-answer', methods=['POST'])
def get_answer():
    data = request.get_json()  # Get JSON data from request
    print("Received data:", data)
    if 'query' not in data:
        return jsonify({'error': 'No query provided'}), 400
    
    query_text = data['query']  # Get the query from the request
    item = data['selectedItem']
   
    response = get_response(query_text,item)# Get the response using the query
    

    print("Sending result:", response)
    return jsonify({'isMe': 'false','response': response})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)