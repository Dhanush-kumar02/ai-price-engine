import streamlit as st
import pandas as pd
from shopping_api import search_product
from engine import get_best_price

st.title("🛒 Real-Time Price Comparison Engine")

product = st.text_input("Enter Product Name:")

if st.button("Search"):

    with st.spinner("Searching real-time prices..."):
        results = search_product(product)

    if not results:
        st.error("No results found.")
    else:
        df = pd.DataFrame(results)
        st.dataframe(df)

        best = get_best_price(results)

        st.success(f"💰 Best Price: {best['website']} at ₹{best['price']}")
        st.info(f"⭐ Rating: {best['rating']}")
        st.markdown(f"[🔗 Buy Here]({best['link']})")