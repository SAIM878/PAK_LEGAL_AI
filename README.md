# PakLegal AI 🇵🇰⚖️  
### Pakistan’s Intelligent Law and Order Assistant
![PakLegal AI Architecture](assets/pic.png)

PakLegal AI is a **domain-specific AI-powered legal assistant** designed to provide **accurate, reliable, and constitutionally grounded legal information** related to Pakistani law.  
Unlike general-purpose chatbots, PakLegal AI focuses on **precision, legal authenticity, and trusted sources**, especially the **Constitution of Pakistan**.

---

## 📌 Project Overview

General-purpose Large Language Models (LLMs) often fail to deliver **exact legal references**, which can be risky for lawyers, students, and researchers.  
PakLegal AI solves this problem by using **Retrieval-Augmented Generation (RAG)** to ensure that every response is **backed by authentic legal documents** sourced from official government repositories.

The system is built as a **mobile-first application** using Flutter and integrates AI models with vector databases for fast and accurate legal retrieval.

---

## 🧠 Key Features

- 🔐 **User Authentication**
  - Secure login and registration using Firebase
- 💬 **AI-Powered Legal Chat**
  - Ask legal questions in natural language
- 📚 **RAG-Based Legal Retrieval**
  - Responses generated using verified legal documents
- 🗂️ **Chat History Management**
  - View, track, and delete past conversations
- 📱 **Cross-Platform Mobile App**
  - Built with Flutter for Android & iOS
- 🔎 **Accurate Legal References**
  - Constitutionally grounded answers with reduced hallucinations

---

## 🏗️ System Architecture

The system follows a modular architecture consisting of:
- **Frontend:** Flutter Mobile Application  
- **Backend:** Flask-based REST API  
- **AI Layer:** RAG Pipeline using LangChain  
- **Vector Database:** ChromaDB / FAISS  
- **Authentication & Storage:** Firebase  
- **LLMs:** Mistral / LLaMA via Hugging Face or Groq  

### Architecture Diagram
> Replace the image below with your actual architecture or workflow diagram.

![PakLegal AI Architecture](assets/architectural_diagram.png)

---

## 🔄 Workflow Overview

1. User submits a legal query via the Flutter app  
2. Query is sent to the Flask backend  
3. Relevant legal documents are retrieved using ChromaDB  
4. LangChain passes context to the LLM  
5. AI generates a legally grounded response  
6. Response is returned and displayed to the user  

---

## 🧰 Technology Stack

### Frontend
- Flutter  
- Dart  

### Backend
- Python  
- Flask  

### AI & NLP
- Retrieval-Augmented Generation (RAG)  
- LangChain  
- Sentence-BERT (SBERT)  
- Hugging Face Models (LLaMA / Mistral)  
- Groq Integration  

### Databases
- Firebase (Authentication & Chat History)  
- ChromaDB / FAISS (Vector Store)

---

## 🎯 Project Objectives

- Provide **accurate and precise legal responses**
- Reduce dependency on unreliable general AI tools
- Enable **fast and efficient legal research**
- Improve accessibility of Pakistani legal knowledge
- Build trust through verified legal sources

---

## 🚧 Constraints & Limitations

- API usage limits for LLM services
- High computational requirements for embeddings
- Limited to Pakistani legal documents (no external paid databases like LexisNexis)

---

## 🚀 Future Enhancements

- 🌍 Multilingual Support (Urdu & Regional Languages)
- 📖 Expanded legal document coverage
- ⚡ Improved scalability and performance
- 🧠 Fine-tuned legal-specific LLMs
- ☁️ Cloud-native deployment improvements

---

## 👨‍💻 Authors

- **Imran Irshad**  
  BS Computer Science  
  Pak-Austria Fachhochschule: Institute of Applied Sciences & Technology  

- **Muhammad Saim Ahmed**  
  BS Computer Science  
  Pak-Austria Fachhochschule: Institute of Applied Sciences & Technology  

---

## 🎓 Academic Supervisor

**Dr. Arshad Iqbal**  
Assistant Professor  
School of Computing Sciences  
Pak-Austria Fachhochschule: Institute of Applied Sciences & Technology  

---

## 📜 License

This project is developed as a **Final Year Project (FYP)** for academic purposes.  
All rights reserved © 2025.
