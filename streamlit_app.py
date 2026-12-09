import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

WHATSAPP_NUMBER = "923390092428"
st.link_button("📱 WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

# ===== PART 1: BAREEZE - NAYI WALI =====
st.subheader("🌸 BAREEZE Airjet Dhanak - Mother Collection")
st.write("Premium Airjet Dhanak | Digital Print Shirt + Dyed Trouser + Digital Dupatta | 100% Fine Quality | Stamp on Fabric")

bareeze = [
 ("Bareeze Mother Collection - Beige", 2650, "bareeze1.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Cream", 2650, "bareeze2.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Purple", 2650, "bareeze3.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Peach", 2650, "bareeze4.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Pink", 2650, "bareeze5.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Green", 2650, "bareeze6.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Teal", 2650, "bareeze7.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Brown", 2650, "bareeze8.jpg.jpeg"),
 ("Bareeze Airjet Dhanak - Grey", 2650, "bareeze9.jpg.jpeg"),
]

for i in range(0, len(bareeze), 3):
    cols = st.columns(3)
    for j, (name, price, img) in enumerate(bareeze[i:i+3]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Pic nahi mili: {img}")
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.write("Airjet Digital Print Dhanak Shirt + Trouser + Dupatta")
            st.link_button(f"📱 WhatsApp Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

st.divider()

# ===== PART 2: LEATHER JACKETS - PURANI WALI =====
st.subheader("🧥 Original Leather Jackets - Premium Collection")
st.write("100% Original Leather | Rs. 19000 to 22000")

jackets = [
 ("Tan Brown Leather Jacket", 19000, "jacket1.jpg.jpeg"),
 ("Red Leather Jacket", 19500, "jacket2.jpg.jpeg"),
 ("Black Leather Jacket", 20000, "jacket3.jpg.jpeg"),
 ("Vintage Brown Leather Coat", 22000, "jacket4.jpg.jpeg"),
 ("Black Biker Leather Jacket", 21000, "jacket5.jpg.jpeg"),
 ("Black Cafe Racer Leather Jacket", 20500, "jacket6.jpg.jpeg"),
 ("Dark Brown Leather Jacket", 19000, "jacket7.jpg.jpeg"),
 ("Light Brown Collar Leather Jacket", 21500, "jacket8.jpg.jpeg"),
]

for i in range(0, len(jackets), 2):
    cols = st.columns(2)
    for j, (name, price, img) in enumerate(jackets[i:i+2]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.link_button(f"📱 WhatsApp Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

st.divider()

# ===== PART 3: PURANI WALI 37 PRODUCTS =====
st.subheader("🛍️ Fashion, Beauty & Skincare - Purani Collection")

all_files = [f for f in os.listdir(".") if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
old_files = [f for f in all_files if not f.lower().startswith("jacket") and not f.lower().startswith("bareeze")]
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
            st.link_button(f"📱 WhatsApp Order - Product {idx+1}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Product {idx+1} order karna hai.")

st.divider()
st.write("📱 WhatsApp: 03390092428 | 🌐 Website: https://adilfashion-beauty.streamlit.app")
