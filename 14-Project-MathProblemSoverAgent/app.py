import validators
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langchain_core.output_parsers import StrOutputParser
from langchain_core.tools import tool
from langchain.agents import create_agent

## Streamlit app
st.set_page_config(page_title="Maths Problem Solver")
st.title("Maths Homewoker Finisher")
st.subheader("Your Maths Problem")

@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression."""

    try:
        result = eval(expression)
        return str(result)

    except Exception as e:
        return f"Calculation error: {e}"

tools=[calculator]
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
prompt=ChatPromptTemplate([
    ("system","You are an intelligent Maths Problem solver. You will get statement you need to generate math expression from it and solve it."),
    ("human","Sovle the question :{text}")
])

question=st.text_input(label="your Maths Problem",label_visibility="collapsed",placeholder="Maths Problems")


agent = create_agent(
    model=model,
    tools=tools,
    system_prompt="You are a mathematical assistant."
)


if st.button("solve"):
    prompt=prompt.invoke({
        "text":question
    })
    #st.write(promp    t)

    response=agent.invoke(prompt)

    st.write(response["messages"][-1].content)