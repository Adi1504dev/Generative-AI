
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Answer the user's query."),
    ("human", "Question: {question}")
])


def generate_response(question, api_key, llm, temperature, max_token):

    # Initialize LLM
    model = ChatOpenAI(
        model=llm,
        temperature=temperature,
        api_key=api_key,
        max_tokens=max_token
    )

    # Create LCEL chain
    chain = prompt | model | StrOutputParser()

    # Execute chain
    answer = chain.invoke({
        "question": question
    })

    return answer


# Streamlit UI
st.title("Enhanced Q&A Chatbot with OpenAI")

api_key = st.sidebar.text_input(
    "Enter your OpenAI API Key",
    type="password"
)

llm = st.sidebar.selectbox(
    "Select LLM model:",
    ["gpt-5-mini", "gpt-4o"]
)

temperature = st.sidebar.slider(
    "Temperature",
    0.0, 1.0, 0.2
)

max_token = st.sidebar.slider(
    "Max Token",
    1, 300, 150
)

# Main interface
st.write("Go ahead and ask any question")

user_input = st.text_input("You:")

if user_input:
    if api_key:
        response = generate_response(
            user_input,
            api_key,
            llm,
            temperature,
            max_token
        )
        st.write(response)
    else:
        st.warning("Please enter your OpenAI API key.")
else:
    st.write("Please provide a query.")
