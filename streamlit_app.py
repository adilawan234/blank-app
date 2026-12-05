import streamlit as st

st.title("Adil Fashion & Beauty Hub 👗")
st.write("Gents, Ladies & Kids - Sab Kuch - Cash on Delivery All Pakistan")

st.image("https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=600", caption="New Collection")

# Sab products aur unki price
products = {
    "Gents Suit": 3500,
    "Pant Shirt": 2500,
    "Trouser": 1800,
    "Waistcoat Suit": 5000,
    "Female Suit - Printed": 2800,
    "Female Suit - Embroidery": 4500,
    "One Piece": 1800,
    "2 Piece": 3000,
    "3 Piece": 4200,
    "Under Garments - Male": 800,
    "Under Garments - Female": 900,
    "Night Suit": 2500,
    "Kids Suit": 2000,
    "Salwar Kameez": 2600,
    "Trouser - Ladies": 1700,
    "Paint Shirt": 2400,
    "Sport Kit": 3000,
}

cheez = st.selectbox("Apko kya chahiye?", list(products.keys()))
price = products[cheez]
st.write(cheez + " ki price " + str(price) + " hai")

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
