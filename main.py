import os
import streamlit as st
import pickle
import time
from dotenv import load_dotenv
from langchain.llms import OpenAI
# from langchain.document_loaders import UnstructuredURLLoader
from langchain.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQAWithSourcesChain

load_dotenv(dotenv_path='config/.env')

file_path = 'faiss_store_openai.pkl'
llm = OpenAI(temperature=0.9, max_tokens=500, model_name="davinci-002", openai_api_key = os.getenv("OPENAI_API_KEY"))

st.title('News Research Tool')

st.sidebar.title('News Article Urls')

urls = []
for i in range(3):
    url = st.sidebar.text_input(f'URL {i+1}')
    urls.append(url)


process_url_clicked = st.sidebar.button('Process Urls')

main_placeholder = st.empty()

if process_url_clicked:
    # loader = UnstructuredURLLoader(urls = urls)
    loader = WebBaseLoader(urls)
    main_placeholder.text("Data Loading...Started...✅✅✅")
    data = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n","\n", ".", ","],
        chunk_size=1000
    )
    main_placeholder.text("Text Splitter...Started...✅✅✅")
    docs = text_splitter.split_documents(data)
    if not docs:
        st.error("No documents found. Please check the URLs.")
        st.stop()
    embeddings = OpenAIEmbeddings()
    vector_store_openai =  FAISS.from_documents(docs, embeddings)
    main_placeholder.text("Embedding Vector Started Building...✅✅✅")
    time.sleep(2)

    with open(file_path, 'wb') as f:
        pickle.dump(vector_store_openai, f)

query = main_placeholder.text_input("Question: ")
if query:
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            vector_store = pickle.load(f)
            chain = RetrievalQAWithSourcesChain.from_llm(llm=llm, retriever=vector_store.as_retriever())
            result = chain({'question': query}, return_only_outputs=True)
            st.header("Answer")
            st.write(result["answer"])

            sources = result.get('sources', '')
            if sources:
                st.subheader("Sources:")
                sources_list = sources.split('\n')
                for source in sources_list:
                    st.write(source)

            
