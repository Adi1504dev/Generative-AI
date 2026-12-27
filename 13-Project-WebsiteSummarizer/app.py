import validators
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langchain_community.document_loaders import YoutubeLoader, UnstructuredURLLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.chains.summarize import load_summarize_chain
## Streamlit app
st.set_page_config(page_title="LangChain Summarizer - Youtube and Website")
st.title("Langchain: Summarizer Text From YT or website")
st.subheader("Summarize URL")
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
prompt=ChatPromptTemplate([
    ("system","You are an intelligent summarizer"),
    ("human","summarize as per the data :{text}")
]
)

chain=load_summarize_chain(llm=model
,
chain_type='stuff',prompt=prompt,document_variable_name='text',verbose=True)



url=st.text_input("URL",label_visibility="collapsed",placeholder="Enter URL")

if st.button("Summarize"):
    if not validators.url(url):
        st.error("Please enter valid URL")
    else:
        try:
            with st.spinner("waiting"):
                ## Loading data 
              if ".youtube.com" in url:
                #https://www.youtube.com/watch?v=aircAruvnKk
                loader=YoutubeLoader.from_youtube_url(url,add_video_info=True)
              else:
                #givhttps://www.python.org/about/
                loader=UnstructuredURLLoader(urls=[url],ssl_verify=False,
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"})               
              data=loader.load()
              st.write("Number of documents:", len(data))
              result=chain.invoke({"input_documents": data})
              st.write("summary generated !")
              st.write(result["output_text"])
        except:
            st.write("failed to generate summary")