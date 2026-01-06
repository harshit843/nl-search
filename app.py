import streamlit as st
from search.query_router import route_query

st.set_page_config(page_title="NL Search", layout="centered")

st.title("🔍 Natural Language Search (SQLite + FAISS)")
st.write("Ask questions about employees or products in plain English")

query = st.text_input(
    "Example: employees in engineering | products similar to mouse"
)

if st.button("Search"):
    if not query.strip():
        st.warning("Please enter a query")
    else:
        result = route_query(query)

        st.subheader(result["title"])

        if result["data"]:
            st.table(result["data"])
        else:
            st.info("No results found. Try another query.")
