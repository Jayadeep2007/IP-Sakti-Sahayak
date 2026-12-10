# ⚖️ IP-SAKTI Sahayak
### AI Regulatory & Knowledge Assistant

*Making legal information easier to access and understand with AI.*

## 👋 About the Project

Understanding legal documents can sometimes be difficult because they contain complex terminology and lengthy explanations.

To make this easier, we developed **IP-SAKTI Sahayak**, an AI-powered knowledge assistant that helps users find and understand information from legal documents.

Users can ask questions in simple English and receive answers generated using relevant information retrieved from the documents.

Our main aim is to make legal information more accessible through the use of Artificial Intelligence and modern document retrieval techniques.

## 👥 Team Members

This project is developed by the following team members:

| S.No | Name | Student ID |
|---|---|---|
| 1 | Jayadeep Ram | 250200003 |
| 2 | Naga Saranya | 250200581 |
| 3 | Thirumala Reddy | 250200187 |



## 🎯 Project Objectives

- Make legal information easier to access.
- Help users understand complex legal language.
- Reduce the time spent manually searching through lengthy documents.
- Generate answers using relevant document content.
- Display source documents and page references.
- Explore the practical use of AI in real-world applications.

## ✨ Key Features

- **AI-Powered Answers:** Generates responses using Google Gemini AI.
- **Smart Document Search:** Finds relevant information using semantic search.
- **Document-Based Responses:** Uses retrieved document content to generate answers.
- **Source References:** Displays relevant document names and page numbers.
- **Interactive Chat Interface:** Allows users to ask questions and receive responses.
- **Multiple API Keys:** Supports separate Gemini API keys with automatic fallback handling.
- **Simple User Interface:** Built using Streamlit for an easy user experience.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| Google Gemini AI | AI-powered answer generation |
| ChromaDB | Vector database |
| Sentence Transformers | Text embedding generation |
| Retrieval-Augmented Generation (RAG) | Document-based question answering |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

## 🔍 How the Application Works

We implemented a technique called **Retrieval-Augmented Generation (RAG)**.

Instead of depending only on the AI model's existing knowledge, the application first searches its available documents for relevant information. That information is then passed to Gemini to generate a contextual answer.

### Application Workflow

```text
       User Question
             |
             v
      Streamlit Interface
             |
             v
       Semantic Search
             |
             v
          ChromaDB
             |
             v
    Relevant Document Retrieval
             |
             v
      Context Preparation
             |
             v
       Google Gemini AI
             |
             v
      Generated Answer
             |
             v
    Answer with References
```

## 📁 Project Structure

```text
IP-SAKTI Sahayak/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   └── rag/
│       ├── extract_text.py
│       ├── chunk_text.py
│       ├── create_embeddings.py
│       ├── semantic_search.py
│       └── generate_answer.py
│
├── documents/
│
└── chroma_db/
```

*Note: The folder structure represents the main project components. Generated database files and additional folders may vary depending on the setup.*

## 🚀 Getting Started

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Jayadeep2007/IP-Sakti-Sahayak.git
```

### 2. Navigate to the Project Folder

```bash
cd IP-SAKTI-Sahayak
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Keys

The application uses Google Gemini AI for generating responses.

Get your API keys from:

https://aistudio.google.com/apikey

For Streamlit Cloud, configure the keys in the application's Secrets settings.

Example:

```toml
GEMINI_API_KEY_1 = "YOUR_API_KEY_1"
GEMINI_API_KEY_2 = "YOUR_API_KEY_2"
GEMINI_API_KEY_3 = "YOUR_API_KEY_3"
```

Additional keys can be configured using the same naming convention supported by the application.

**Security note:** Never upload actual API keys or sensitive credentials to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Once the application starts, open the local URL provided by Streamlit.

## 🌐 Live Application

Try the deployed application here:

**[IP-SAKTI Sahayak – Live Demo](https://ip-sakti-sahayak-eta.streamlit.app/)**

## 📚 What We Learned

While developing this project, we gained practical experience in:

- Developing interactive applications using Python and Streamlit.
- Extracting and processing text from PDF documents.
- Breaking large documents into smaller text chunks.
- Generating embeddings using Sentence Transformers.
- Storing and retrieving information using ChromaDB.
- Integrating Google Gemini AI into an application.
- Implementing a Retrieval-Augmented Generation workflow.
- Managing API keys and application secrets.
- Deploying applications using Streamlit Community Cloud.

## 🔮 Future Improvements

We would like to improve the application further by adding:

- Support for additional legal documents.
- Multilingual question answering.
- Improved document search and retrieval accuracy.
- PDF upload and document analysis.
- Better source citation and reference handling.
- Improved chat history and user experience.

## ⚠️ Disclaimer

IP-SAKTI Sahayak is developed for educational and informational purposes.

The responses generated by the application should not be considered professional legal advice. Users should verify important information with authoritative sources or consult a qualified legal professional.

## 🎓 Project Information

**Project Name:** IP-SAKTI Sahayak

**Course:** CDS208 – Emerging Tools and Applications

**Domain:** Artificial Intelligence and Legal Technology

**Project Type:** AI-Powered Knowledge Assistant

**GitHub Repository:** https://github.com/Jayadeep2007/IP-Sakti-Sahayak

---

### Made with ❤️, Python and AI.

*Our goal is to make complex legal information easier to explore through technology.*
## 💬 Example Questions

Users can explore legal information by asking questions in natural language.

Some example questions include:

- What is intellectual property?
- What is the difference between a patent and a trademark?
- What are the basic requirements for patent registration?
- What rights are provided under copyright law?

The application retrieves relevant information from its available documents and generates contextual responses with source references when available.

## 📖 Tips for Better Results

- Ask clear and specific questions.
- Include relevant legal terms when possible.
- Review the source references provided with each answer.
- Verify important legal information using official sources.
