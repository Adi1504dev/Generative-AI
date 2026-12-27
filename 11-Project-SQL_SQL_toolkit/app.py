
import streamlit as st
from pathlib import Path

from sqlalchemy import create_engine

from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.utilities import SQLDatabase
from langchain_community.callbacks.streamlit import StreamlitCallbackHandler

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# ---------------------------------------
# 1. Streamlit Configuration
# ---------------------------------------

st.set_page_config(
    page_title="LangChain: Chat with SQL DB",
    page_icon="🗄️"
)

st.title("LangChain: Chat with SQL DB")


# ---------------------------------------
# 2. Load Environment Variables
# ---------------------------------------

load_dotenv()


# ---------------------------------------
# 3. Initialize LLM
# ---------------------------------------

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# ---------------------------------------
# 4. Configure SQLite Database
# ---------------------------------------

@st.cache_resource(ttl="2h")
def configure_db():

    dbFilePath = (
        Path(__file__).parent / "student.db"
    ).resolve()

    if not dbFilePath.exists():
        raise FileNotFoundError(
            f"Database not found: {dbFilePath}"
        )

    engine = create_engine(
        f"sqlite:///{dbFilePath.as_posix()}",
        connect_args={
            "check_same_thread": False
        }
    )

    return SQLDatabase(engine)


db = configure_db()


# ---------------------------------------
# 5. Initialize SQL Agent
# ---------------------------------------

agent = create_sql_agent(
    llm=model,
    db=db,
    verbose=True,
    agent_type="tool-calling"
)


'''
What is st.session_state?
Streamlit reruns the entire script when a user interacts with a widget.

Normally, variables are recreated during each rerun.

Session state allows us to preserve information across these reruns within the user's session.

Here, we are storing the conversation messages.

'''

# ---------------------------------------
# 6. Initialize Chat History
# ---------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "How can I help you?"
        }
    ]


# ---------------------------------------
# 7. Clear Chat History
# ---------------------------------------

if st.sidebar.button("Clear Message History"):

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "How can I help you?"
        }
    ]


# ---------------------------------------
# 8. Display Previous Messages
# ---------------------------------------
'''
What does st.chat_message() do?
It creates a chat bubble.
st.chat_message("user")-- user msg bubble

st.chat_message("assistant")- assistant msg bubble


state--
[
    {
        "role": "assistant",
        "content": "How can I help you?"
    },
    {
        "role": "user",
        "content": "Show all students"
    },
    {
        "role": "assistant",
        "content": "There are five students."
    }
]
'''
for msg in st.session_state.messages:

    st.chat_message(msg["role"]).write(
        msg["content"]
    )


# ---------------------------------------
# 9. Capture User Query
# ---------------------------------------

user_query = st.chat_input(
    placeholder="Ask anything from the database"
)


# ---------------------------------------
# 10. Execute SQL Agent
# ---------------------------------------

if user_query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):

        streamlit_callback = StreamlitCallbackHandler(
            st.container()
        )

        try:

            response = agent.invoke(
                {"input": user_query},
                config={
                    "callbacks": [streamlit_callback]
                }
            )

            answer = response["output"]

        except Exception as e:

            answer = f"Something went wrong: {str(e)}"

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.write(answer)
