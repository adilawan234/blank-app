import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

WHATSAPP_NUMBER = "923390092428"
st.link_button("📱 【entity-WhatsApp¦canonical_name=WhatsApp】 par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

# ===== PART 1: LEATHER JACKETS - NAYI WALI =====
st.subheader("🧥 Original Leather Jackets - Premium Collection")
st.write("100% Original Leather | Sizes: M, L, XL, XXL | Rs. 19000 to 22000")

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
            st.link_button(f"📱 【entity-WhatsApp¦canonical_name=WhatsApp】 Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

st.divider()

# ===== PART 2: PURANI WALI PRODUCTS - 37 WALI =====
st.subheader("🛍️ Fashion, Beauty & Skincare - Purani Collection")
st.write("Sardiyon ke best products - Fashion, Beauty, Skincare")

# Jacket wali files ko chhor kar baqi sab purani pics dikhao
all_files = [f for f in os.listdir(".") if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
old_files = [f for f in all_files if not f.lower().startswith("jacket")]
old_files = sorted(old_files)
st.write(f"{len(old_files)} purani products")

for i in range(0, len(old_files), 3):
    cols = st.columns(3)
    for j, img in enumerate(old_files[i:i+3]):
        idx = i + j
        with cols[j]:
            st.image(img, use_container_width=True)
            st.write(f"**Product {idx+1}**")
            st.write(f"**Rs. 999**")
            st.link_button(f"📱 【entity-WhatsApp¦canonical_name=WhatsApp】 Order - Product {idx+1}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Product {idx+1} order karna hai.")

st.divider()
st.write("📱 【entity-WhatsApp¦canonical_name=WhatsApp】: 03390092428 | 🌐 Website: https://adilfashion-beauty.streamlit.app")
