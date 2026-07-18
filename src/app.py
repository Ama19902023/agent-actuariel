import streamlit as st
from agent import poser_question

st.set_page_config(
    page_title="Agent Actuariel IA",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Agent Actuariel IA")
st.markdown("*Propulsé par Llama 3.1 8B — 100% local sur RTX 5060*")

st.sidebar.title("Domaines couverts")
st.sidebar.markdown("""
- ✅ IFRS 17 (BBA, PAA, VFA)
- ✅ Solvency II (SCR, MCR, ORSA)
- ✅ Provisions techniques
- ✅ ALM / Duration
- ✅ Embedded Value
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Posez votre question actuarielle..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyse en cours..."):
            response = poser_question(question)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})