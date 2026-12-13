import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

WHATSAPP_NUMBER = "923390092428"
st.link_button("📱 WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

# ===== PART 1: BATIK 2720 - NAYI WALI - 14 PICS - Rs. 3300 =====
st.subheader("❄️ BATIK 2720 - Winter Collection")
st.write("Best Quality DHANAK | Front Full Heavy Embroidered | Sleeves Heavy Embroidered | Daman Heavy Embroidered | Dhanak Emb Dupatta | Trouser Dyed Dhanak | With Catalog & Bag | After Wash Guaranteed | Same as Original")

batik = [
 ("Batik 2720 - Mehroon", 3300, "batik1.jpg.jpeg"),
 ("Batik 2720 - Mehroon Model", 3300, "batik2.jpg.jpeg"),
 ("Batik 2720 - Black", 3300, "batik3.jpg.jpeg"),
 ("Batik 2720 - Black Model", 3300, "batik4.jpg.jpeg"),
 ("Batik 2720 - Dark Purple", 3300, "batik5.jpg.jpeg"),
 ("Batik 2720 - Dark Purple Model", 3300, "batik6.jpg.jpeg"),
 ("Batik 2720 - Light Purple", 3300, "batik7.jpg.jpeg"),
 ("Batik 2720 - Light Purple Model", 3300, "batik8.jpg.jpeg"),
 ("Batik 2720 - Dark Green", 3300, "batik9.jpg.jpeg"),
 ("Batik 2720 - Dark Green Model", 3300, "batik10.jpg.jpeg"),
 ("Batik 2720 - Design 11", 3300, "batik11.jpg.jpeg"),
 ("Batik 2720 - Design 11 Model", 3300, "batik12.jpg.jpeg"),
 ("Batik 2720 - Design 12", 3300, "batik13.jpg.jpeg"),
 ("Batik 2720 - Design 12 Model", 3300, "batik14.jpg.jpeg"),
]

for i in range(0, len(batik), 3):
    cols = st.columns(3)
    for j, (name, price, img) in enumerate(batik[i:i+3]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Pic nahi mili: {img}")
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}** (Delivery alag)")
            st.write("Full Heavy Embroidered Dhanak + Emb Dupatta")
            st.link_button(f"📱 WhatsApp Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

st.divider()

# ===== PART 2: HANIA - Rs. 2350 =====
st.subheader("🌸 HANIA - Plain Suit With 3D Shawl")
hania = [
 ("Hania - Navy Blue", 2350, "hania1.jpg.jpeg"),
 ("Hania - Black", 2350, "hania2.jpg.jpeg"),
 ("Hania - Teal Blue", 2350, "hania3.jpg.jpeg"),
 ("Hania - Dark Green", 2350, "hania4.jpg.jpeg"),
 ("Hania - Green", 2350, "hania5.jpg.jpeg"),
 ("Hania - Olive + Yellow Shawl", 2350, "hania6.jpg.jpeg"),
 ("Hania - Purple + Yellow Shawl", 2350, "hania7.jpg.jpeg"),
 ("Hania - Black Kashmiri Emboss Shawl", 2350, "hania8.jpg.jpeg"),
]
for i in range(0, len(hania), 3):
    cols = st.columns(3)
    for j, (name, price, img) in enumerate(hania[i:i+3]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.link_button(f"📱 WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

# ===== PART 3: BAREEZE - Rs. 2650 =====
st.subheader("🌸 BAREEZE Airjet Dhanak - Mother Collection")
bareeze = [
 ("Bareeze - Beige", 2650, "bareeze1.jpg.jpeg"),
 ("Bareeze - Cream", 2650, "bareeze2.jpg.jpeg"),
 ("Bareeze - Purple", 2650, "bareeze3.jpg.jpeg"),
 ("Bareeze - Peach", 2650, "bareeze4.jpg.jpeg"),
 ("Bareeze - Pink", 2650, "bareeze5.jpg.jpeg"),
 ("Bareeze - Green", 2650, "bareeze6.jpg.jpeg"),
 ("Bareeze - Teal", 2650, "bareeze7.jpg.jpeg"),
 ("Bareeze - Brown", 2650, "bareeze8.jpg.jpeg"),
 ("Bareeze - Grey", 2650, "bareeze9.jpg.jpeg"),
]
for i in range(0, len(bareeze), 3):
    cols = st.columns(3)
    for j, (name, price, img) in enumerate(bareeze[i:i+3]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.link_button(f"📱 WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

# ===== PART 4: LEATHER JACKETS =====
st.subheader("🧥 Original Leather Jackets")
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
            st.link_button(f"📱 WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

# ===== PART 5: PURANI WALI 37 PRODUCTS =====
st.subheader("🛍️ Fashion, Beauty & Skincare - Purani Collection")
all_files = [f for f in os.listdir(".") if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
old_files = [f for f in all_files if not f.lower().startswith("jacket") and not f.lower().startswith("bareeze") and not f.lower().startswith("hania") and not f.lower().startswith("batik")]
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
