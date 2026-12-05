import streamlit as st

st.title("Adil Fashion & Beauty Hub 👗")
st.write("Sab Products Neeche Dekhein - Pasand Karein - Order Karein - Cash on Delivery")

products = {
    "Gents Suit": {"price": 3500, "img": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=600"},
    "Pant Shirt": {"price": 2500, "img": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600"},
    "Trouser": {"price": 1200, "img": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=600"},
    "Waistcoat Suit": {"price": 5000, "img": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600"},
    "Female Suit - Printed": {"price": 2800, "img": "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=600"},
    "Female Suit - Embroidery": {"price": 4500, "img": "https://images.unsplash.com/photo-1583939003579-730e3918a45a?w=600"},
    "One Piece": {"price": 1800, "img": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600"},
    "2 Piece": {"price": 3000, "img": "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=600"},
    "3 Piece": {"price": 4200, "img": "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=600"},
    "Night Suit": {"price": 2000, "img": "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?w=600"},
    "Kids Suit": {"price": 1500, "img": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=600"},
    "Salwar Kameez": {"price": 2600, "img": "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=600"},
    "Sport Kit": {"price": 3000, "img": "https://images.unsplash.com/photo-1517466787929-bc90951d0974?w=600"},
}

st.write("### Hamare Products")

for naam, data in products.items():
    st.write("---")
    st.image(data["img"], caption=naam)
    st.write("**" + naam + " - Price: " + str(data["price"]) + "**")
    st.write("Order ke liye neeche Form bharein")

st.write("---")
st.write("### Order Form")
cheez = st.selectbox("Konsa Product chahiye?", list(products.keys()))
kitne = st.number_input("Kitne chahiye?", min_value=1, step=1)
total = products[cheez]["price"] * kitne
st.success("Apka Total hai: " + str(total))

naam2 = st.text_input("Apka Naam?")
phone = st.text_input("Apka WhatsApp Number?")
address = st.text_area("Apka Address?")

if st.button("Order Pakka Karein"):
    st.success("Shukriya " + naam2 + "! Apka Order Pakka Ho Gaya Hai.")
    st.write("Apko " + str(kitne) + " " + cheez + " chahiye, Total: " + str(total))

st.link_button("WhatsApp par Order Karein", "https://wa.me/923060272482?text=Salam, mujhe order karna hai")
st.link_button("Facebook Page Dekhein", "https://www.facebook.com/share/p/1C2LPwXNZs/")
