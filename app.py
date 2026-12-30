import streamlit as st
from pipeline import run_pipeline

st.set_page_config(page_title="Text-to-SQL Generator")
st.title("Text-to-SQL Generator")
st.caption("LangChain + Gemini: analysis chains -> routing -> SQL or a support ticket.")

schema = st.text_area("Database context", "Table users(id, name, age, city)", height=100)
question = st.text_input("Question", "Show all users older than 25")

if st.button("Run", type="primary"):
    try:
        with st.spinner("Running the chain..."):
            ticket = run_pipeline(schema, question)
    except Exception as e:
        st.error(f"Could not reach Gemini. Check your API key/model name. Details: {e}")
    else:
        if ticket["status"] == "GENERATED":
            st.code(ticket["reply"]["sql_query"], language="sql")
        else:
            st.warning(ticket["reply"])
        st.json(ticket)
