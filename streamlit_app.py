import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

WHATSAPP_NUMBER = "923390092428"
st.link_button("📱 WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

def find_pic(base):
    for ext in [".jpg.jpeg.jpeg", ".jpg.jpeg", ".jpg", ".jpeg", ".png", ".webp"]:
        if os.path.exists(base + ext):
            return base + ext
    return None

# ===== PART 1: BATIK 2720 - 14 PICS - Rs. 3300 =====
st.subheader("❄️ BATIK 2720 - Winter Collection")
st.write("Best Quality DHANAK | Front Full Heavy Embroidered | Sleeves Heavy Embroidered | Daman Heavy Embroidered | Dhanak Emb Dupatta | Trouser Dyed Dhanak | With Catalog & Bag | After Wash Guaranteed | Same as Original")

batik = [
 ("Batik 2720 - Mehroon", 3300, "batik1"),
 ("Batik 2720 - Mehroon Model", 3300, "batik2"),
 ("Batik 2720 - Black", 3300, "batik3"),
 ("Batik 2720 - Black Model", 3300, "batik4"),
 ("Batik 2720 - Dark Purple", 3300, "batik5"),
 ("Batik 2720 - Dark Purple Model", 3300, "batik6"),
 ("Batik 2720 - Light Purple", 3300, "batik7"),
 ("Batik 2720 - Light Purple Model", 3300, "batik8"),
 ("Batik 2720 - Dark Green", 3300, "batik9"),
 ("Batik 2720 - Dark Green Model", 3300, "batik10"),
 ("Batik 2720 - Design 11", 3300, "batik11"),
 ("Batik 2720 - Design 11 Model", 3300, "batik12"),
 ("Batik 2720 - Design 12", 3300, "batik13"),
 ("Batik 2720 - Design 12 Model", 3300, "batik14"),
]
for i in range(0, len(batik), 3):
    cols = st.columns(3)
    for j, (name, price, base) in enumerate(batik[i:i+3]):
        with cols[j]:
            img = find_pic(base)
            if img:
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Pic nahi mili: {base}")
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}** (Delivery alag)")
            st.write("Full Heavy Embroidered Dhanak + Emb Dupatta")
            st.link_button(f"📱 WhatsApp Order - Rs. {price}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

# ===== PART 2: HANIA - Rs. 2350 =====
st.subheader("🌸 HANIA - Plain Suit With 3D Shawl")
hania = [
 ("Hania - Navy Blue", 2350, "hania1"),
 ("Hania - Black", 2350, "hania2"),
 ("Hania - Teal Blue", 2350, "hania3"),
 ("Hania - Dark Green", 2350, "hania4"),
 ("Hania - Green", 2350, "hania5"),
 ("Hania - Olive + Yellow Shawl", 2350, "hania6"),
 ("Hania - Purple + Yellow Shawl", 2350, "hania7"),
 ("Hania - Black Kashmiri Emboss Shaw
