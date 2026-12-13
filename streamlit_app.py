import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("Adil Fashion & Beauty Hub")
st.write("Fashion - Beauty - Skincare | Cash on Delivery | All Pakistan")

WHATSAPP_NUMBER = "923390092428"
st.link_button("WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()

def find_pic(base):
    for ext in [".jpg.jpeg.jpeg", ".jpg.jpeg", ".jpg", ".jpeg", ".png", ".webp"]:
        if os.path.exists(base + ext):
            return base + ext
    return None

st.subheader("BATIK 2720 - Winter Collection - Rs. 3300")
st.write("Best Quality DHANAK | Full Heavy Embroidered | Emb Dupatta | With Catalog and Bag")

batik = []
batik.append(("Batik 2720 - 1", 3300, "batik1"))
batik.append(("Batik 2720 - 2", 3300, "batik2"))
batik.append(("Batik 2720 - 3", 3300, "batik3"))
batik.append(("Batik 2720 - 4", 3300, "batik4"))
batik.append(("Batik 2720 - 5", 3300, "batik5"))
batik.append(("Batik 2720 - 6", 3300, "batik6"))
batik.append(("Batik 2720 - 7", 3300, "batik7"))
batik.append(("Batik 2720 - 8", 3300, "batik8"))
batik.append(("Batik 2720 - 9", 3300, "batik9"))
batik.append(("Batik 2720 - 10", 3300, "batik10"))
batik.append(("Batik 2720 - 11", 3300, "batik11"))
batik.append(("Batik 2720 - 12", 3300, "batik12"))
batik.append(("Batik 2720 - 13", 3300, "batik13"))
batik.append(("Batik 2720 - 14", 3300, "batik14"))

for i in range(0, len(batik), 3):
    cols = st.columns(3)
    for j in range(len(batik[i:i+3])):
        name, price, base = batik[i:i+3][j]
        with cols[j]:
            img = find_pic(base)
            if img:
                st.image(img, use_container_width=True)
            st.write(name)
            st.write(f"Rs. {price}")
            st.link_button("WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

st.subheader("HANIA - Plain Suit With 3D Shawl - Rs. 2350")
hania = []
hania.append(("Hania - 1", 2350, "hania1"))
hania.append(("Hania - 2", 2350, "hania2"))
hania.append(("Hania - 3", 2350, "hania3"))
hania.append(("Hania - 4", 2350, "hania4"))
hania.append(("Hania - 5", 2350, "hania5"))
hania.append(("Hania - 6", 2350, "hania6"))
hania.append(("Hania - 7", 2350, "hania7"))
hania.append(("Hania - 8", 2350, "hania8"))

for i in range(0, len(hania), 3):
    cols = st.columns(3)
    for j in range(len(hania[i:i+3])):
        name, price, base = hania[i:i+3][j]
        with cols[j]:
            img = find_pic(base)
            if img:
                st.image(img, use_container_width=True)
            st.write(name)
            st.write(f"Rs. {price}")
            st.link_button("WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

st.subheader("BAREEZE - Mother Collection - Rs. 2650")
bareeze = []
bareeze.append(("Bareeze - 1", 2650, "bareeze1"))
bareeze.append(("Bareeze - 2", 2650, "bareeze2"))
bareeze.append(("Bareeze - 3", 2650, "bareeze3"))
bareeze.append(("Bareeze - 4", 2650, "bareeze4"))
bareeze.append(("Bareeze - 5", 2650, "bareeze5"))
bareeze.append(("Bareeze - 6", 2650, "bareeze6"))
bareeze.append(("Bareeze - 7", 2650, "bareeze7"))
bareeze.append(("Bareeze - 8", 2650, "bareeze8"))
bareeze.append(("Bareeze - 9", 2650, "bareeze9"))

for i in range(0, len(bareeze), 3):
    cols = st.columns(3)
    for j in range(len(bareeze[i:i+3])):
        name, price, base = bareeze[i:i+3][j]
        with cols[j]:
            img = find_pic(base)
            if img:
                st.image(img, use_container_width=True)
            st.write(name)
            st.write(f"Rs. {price}")
            st.link_button("WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

st.subheader("Original Leather Jackets")
jackets = []
jackets.append(("Jacket - 1", 19000, "jacket1"))
jackets.append(("Jacket - 2", 19500, "jacket2"))
jackets.append(("Jacket - 3", 20000, "jacket3"))
jackets.append(("Jacket - 4", 22000, "jacket4"))
jackets.append(("Jacket - 5", 21000, "jacket5"))
jackets.append(("Jacket - 6", 20500, "jacket6"))
jackets.append(("Jacket - 7", 19000, "jacket7"))
jackets.append(("Jacket - 8", 21500, "jacket8"))

for i in range(0, len(jackets), 2):
    cols = st.columns(2)
    for j in range(len(jackets[i:i+2])):
        name, price, base = jackets[i:i+2][j]
        with cols[j]:
            img = find_pic(base)
            if img:
                st.image(img, use_container_width=True)
            st.write(name)
            st.write(f"Rs. {price}")
            st.link_button("WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")
st.divider()

st.subheader("Purani Collection - Fashion Beauty Skincare")
all_files = [f for f in os.listdir(".") if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
old_files = []
for f in all_files:
    low = f.lower()
    if low.startswith("jacket"):
        continue
    if low.startswith("bareeze"):
        continue
    if low.startswith("hania"):
        continue
    if low.startswith("batik"):
        continue
    old_files.append(f)
old_files = sorted(old_files)
st.write(f"{len(old_files)} purani products")

for i in range(0, len(old_files), 3):
    cols = st.columns(3)
    for j in range(len(old_files[i:i+3])):
        img = old_files[i:i+3][j]
        idx = i + j
        with cols[j]:
            st.image(img, use_container_width=True)
            st.write(f"Product {idx+1}")
            st.write("Rs. 999")
            st.link_button(f"WhatsApp Order - Product {idx+1}", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Product {idx+1} order karna hai.")
st.divider()
st.write("WhatsApp: 03390092428 | Website: https://adilfashion-beauty.streamlit.app")
