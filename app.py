import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from langchain_openai import ChatOpenAI
import os

load_dotenv()

openrouter_api_key=os.getenv("OPENROUTER_API_KEY")

st.set_page_config(page_title="ChatAI", page_icon="☢")
st.title("ChatAI")

if("chat_history_list" not in st.session_state):
    st.session_state.chat_history_list=[]

def ai_response(query, chat_history,system=None):
    template="""
    system : {system}
    chat history: {chat_history} 
    User question: {user_question}
    """
    prompt=ChatPromptTemplate.from_template(template)
    llm=ChatOpenAI(
    model="deepseek/deepseek-r1-0528:free", 
    temperature=0.7,
    streaming=True)
    chain=prompt|llm|StrOutputParser()
    system_prompt = system if system else "Your are an AI Assistant that replies to user queries with short and precise response."
    return chain.stream({
        "system":system_prompt,
        "chat_history":chat_history,
        "user_question":query
    })

for message in st.session_state.chat_history_list:
    if(isinstance(message,HumanMessage)):
        with st.chat_message("Human"):
            st.markdown(message.content)
    else:
        with st.chat_message("AI"):
            st.markdown(message.content)
        
with st.sidebar.expander("⚙️ Configure system prompt", expanded=False):
    system_prompt = st.text_input(
        "System prompt:",
        placeholder="ex: Only use french language."
    )
 
user_input=st.chat_input("Ask something...")
if(user_input is not None and user_input!=""):
    st.session_state.chat_history_list.append(HumanMessage(user_input))
    with st.chat_message("Human"):
        st.markdown(user_input)
    with st.chat_message("AI"):
        response_ai=st.write_stream(ai_response(query=user_input,chat_history=st.session_state.chat_history_list,system=system_prompt))
    st.session_state.chat_history_list.append(AIMessage(response_ai))

def export_chat_as_text(chat_history):
    lines = []
    for msg in chat_history:
        if isinstance(msg, HumanMessage):
            lines.append(f"Human: {msg.content}")
        elif isinstance(msg, AIMessage):
            lines.append(f"AI: {msg.content}")
    return "\n".join(lines)

if st.session_state.chat_history_list:
    text_data = export_chat_as_text(st.session_state.chat_history_list)
    st.sidebar.download_button(
        label="📥Download Conversation as .txt",
        data=text_data,
        file_name="chat_transcript.txt",
        mime="text/plain"
    )




