import streamlit as st

from agent import responder

st.set_page_config(
    page_title="MobiAssist",
    page_icon="🤖",
    layout="centered"
)

st.title("MobiAssist")
st.caption("Assistente Virtual de Atendimento Comercial")

with st.sidebar:
    st.header("Sobre o projeto")

    st.write(
        "Assistente inteligente para atendimento "
        "comercial de eventos."
    )

    st.write("Modelo: Qwen 2.5 3B")
    st.write("Execução: Ollama local")

    if st.button("Limpar conversa"):
        st.session_state.mensagens = []
        st.rerun()

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

pergunta = st.chat_input("Como posso ajudar?")

if pergunta:
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        with st.spinner("Analisando sua mensagem..."):
            resposta = responder(
                pergunta,
                st.session_state.mensagens
            )

        st.markdown(resposta)

    st.session_state.mensagens.append({
        "role": "user",
        "content": pergunta
    })

    st.session_state.mensagens.append({
        "role": "assistant",
        "content": resposta
    })