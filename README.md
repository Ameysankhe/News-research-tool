# 📰 News Research Tool

A user-friendly **news research tool** designed for effortless information retrieval.  
Users can input article URLs and ask questions to receive **relevant insights**.

---

## 🚀 Features

- **Load URLs or Upload Files**  
  - Paste article URLs directly, or upload a text file containing multiple URLs.

- **Content Extraction**  
  - Process article content using **LangChain's UnstructuredURL Loader**.

- **Smart Information Retrieval**  
  - Construct embeddings with **OpenAI's embeddings**.  
  - Use **FAISS** (a powerful similarity search library) to quickly retrieve the most relevant information.

- **Ask Questions, Get Answers**  
  - Interact with **LLMs (ChatGPT)** by asking queries.  
  - Receive contextual answers **with source URLs** for traceability.

---

## 🛠️ Tech Stack

- **Python**
- [LangChain](https://www.langchain.com/)
- [OpenAI API](https://platform.openai.com/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [Streamlit](https://streamlit.io/)

---

## 📦 Get started

1. Clone the repository:
   ```bash
   git clone https://github.com/Ameysankhe/News-research-tool.git
   cd News-research-tool
    ```

2. Create & Activate Virtual Environment:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS / Linux
    source venv/bin/activate
    ```

3. Install Dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Set Up Environment Variables:  
    Create a `.env` file in `config/` with your OpenAI API key:  
    ```
    OPENAI_API_KEY=your_api_key_here
    ```

5. Run the Streamlit app:  
    ```bash
    streamlit run main.py
    ```
---

## 📖 Example Workflow

1. **Input** a news article URL.  
2. The tool **loads and processes** the article.  
3. **Enter a query**, e.g., *"What is the main outcome of the summit?"*  
4. **Receive** a concise answer, along with the **original source link**. 

