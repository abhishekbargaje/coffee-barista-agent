import streamlit as st
import json
from agent import generate_barista_response

st.set_page_config(page_title="Cloud Coffee Barista", page_icon="☕")
st.title("☕ AI Coffee Barista Assistant")

with st.sidebar:
    st.header("📋 Live Menu")
    with open("menu.json") as f:
        menu_items = json.load(f)
    for item in menu_items:
        st.markdown(f"**{item['name']}** - ${item['price']:.2f}")
        st.caption(f"Tags: {', '.join(item['tags'])} | Allergens: {', '.join(item['allergens']) or 'None'}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("What would you like today? (e.g., 'I want a dairy-free iced drink')"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response_text = generate_barista_response(st.session_state.messages)
        st.markdown(response_text)
        st.session_state.messages.append({"role": "assistant", "content": response_text})
