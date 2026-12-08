import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

WHATSAPP_NUMBER = "923390092428"
st.link_button("📱 WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

st.subheader("🧥 Original Leather Jackets - Premium Collection")
st.write("100% Original Leather | Sizes: M, L, XL, XXL")

jackets = [
 ("Tan Brown Leather Jacket - Original Leather", 19000, "jacket1.jpg.jpeg"),
 ("Red Leather Jacket - Original Leather", 19500, "jacket2.jpg.jpeg"),
 ("Black Leather Jacket - Original Leather", 20000, "jacket3.jpg.jpeg"),
 ("Vintage Brown Leather Coat - Original Leather", 22000, "jacket4.jpg.jpeg"),
 ("Black Biker Leather Jacket - Original Leather", 21000, "jacket5.jpg.jpeg"),
 ("Black Cafe Racer Leather Jacket - Original", 20500, "jacket6.jpg.jpeg"),
 ("Dark Brown Leather Jacket - Original Leather", 19000, "jacket7.jpg.jpeg"),
 ("Light Brown Collar Leather Jacket - Original", 21500, "jacket8.jpg.jpeg"),
]

for i in range(0, len(jackets), 2):
    cols = st.columns(2)
    for j, (name, price, img) in enumerate(jackets[i:i+2]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Pic nahi mili: {img}")
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.link_button(f"📱 WhatsApp Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

st.divider()
st.write("📱 WhatsApp: 03390092428 | 🌐 Website: https://adilfashion-beauty.streamlit.app")
