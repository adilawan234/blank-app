import streamlit as st

st.title("Adil Fashion & Beauty Hub 👗")
st.write("New Suits & Beauty Products - Cash on Delivery All Pakistan")

st.image("https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=600", caption="New Collection")

cheez = st.selectbox("Apko kya chahiye?", ["suit", "beauty"])

if cheez == "suit":
    price = 2500
    st.write("Suit ki price 2500 hai")
else:
    price = 1999
    st.write("Beauty ki price 1999 hai")

kitne = st.number_input("Kitne chahiye?", min_value=1, step=1)
total = price * kitne

st.success("Apka Total hai: " + str(total) + " - Cash on Delivery hai")

st.write("---")
st.write("### Order Form")

naam = st.text_input("Apka Naam?")
phone = st.text_input("Apka WhatsApp Number?")
address = st.text_area("Apka Address?")

if st.button("Order Pakka Karein"):
    st.success("Shukriya " + naam + "! Apka Order Pakka Ho Gaya Hai.")
    st.write("Apko " + str(kitne) + " " + cheez + " chahiye, Total: " + str(total))
    st.write("Hum apko " + phone + " par call karenge.")
    st.write("Address: " + address)

st.link_button("WhatsApp par Order Karein", "https://wa.me/923060272482?text=Salam, mujhe order karna hai")
st.link_button("Facebook Page Dekhein", "https://www.facebook.com/share/p/1C2LPwXNZs/")
