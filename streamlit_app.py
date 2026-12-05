import streamlit as st

st.title("Adil Fashion - Calculator")

cheez = st.selectbox("Apko kya chahiye?", ["suit", "beauty"])

if cheez == "suit":
    price = 2500
    st.write("Suit ki price 2500 hai")
else:
    price = 1999
    st.write("Beauty ki price 1999 hai")

kitne = st.number_input("Kitne chahiye?", min_value=1, step=1)
total = price * kitne

st.write("Apka Total hai: " + str(total))
st.write("Cash on Delivery hai")
