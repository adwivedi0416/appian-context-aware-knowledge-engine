import streamlit as st
from retrieval.retrieve import retrieve

st.title("Context-Aware Knowledge Panel")

claim_type = st.selectbox("Claim Type", ["Flood", "Fire", "Health"])
state = st.selectbox("State", ["Florida", "Texas", "California"])

if st.button("Show Relevant Policies"):
    results = retrieve({"claim_type": claim_type, "state": state})
    for r in results:
        st.markdown(f"### {r['document']}")
        st.markdown(f"Page {r['page']} | Paragraph {r['paragraph']}")
        st.markdown(r['excerpt'])
