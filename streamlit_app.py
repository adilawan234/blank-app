import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

# --- TUMHARA 【entity-WHATSAPP¦canonical_name=WhatsApp】 AUR FACEBOOK ---
WHATSAPP_NUMBER = "923390092428"
FACEBOOK_URL = "https://facebook.com/adilfashionbeauty"
# 【entity-Facebook¦canonical_name=Facebook】 ka asli link milte hi yahan badal dena
# ----------------------------------------

st.link_button("📱 【entity-WhatsApp¦canonical_name=WhatsApp】 par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Adil Fashion & Beauty Hub se order karna hai.")
st.link_button("📘 Facebook Page Dekho", FACEBOOK_URL)
st.link_button("🌐 Website Link Copy Karo", "https://adilfashion-beauty.streamlit.app")

st.divider()

files = [f for f in os.listdir(".") if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
files = sorted(files)
st.write(f"{len(files)} pics mili")

for i in range(0, len(files), 3):
    cols = st.columns(3)
    for j, img in enumerate(files[i:i+3]):
        idx = i + j
        with cols[j]:
            st.image(img, use_container_width=True)
            st.write(f"**Product {idx+1}**")
            st.write(f"**Rs. 999**")
            st.link_button(f"【entity-WhatsApp¦canonical_name=WhatsApp】 Order - Product {idx+1}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Product {idx+1} order karna hai. Mera naam aur address ye hai:")

st.divider()
st.subheader("📦 Order Karne Ka Tareeqa")
st.write("1. Product pasand karo  2. WhatsApp button dabao  3. Naam + Address bhejo  4. Cash on Delivery par parcel milega")
st.link_button("📱 WhatsApp - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}")
st.link_button("📘 Facebook Page", FACEBOOK_URL)
st.write("📱 WhatsApp: 03390092428")
