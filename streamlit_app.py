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
    # agar exact naam na mile to folder me us naam se milta julta file dhoondo
    for f in os.listdir("."):
        if f.lower().startswith(base.lower()):
            return f
    return None

def show_products(title, items, cols_n=3):
    st.subheader(title)
    for i in range(0, len(items), cols_n):
        cols = st.columns(cols_n)
        for j in range(len(items[i:i+cols_n])):
            name, price, base = items[i:i+cols_n][j]
            with cols[j]:
                img = find_pic(base) if base else None
                if img:
                    st.image(img, use_container_width=True)
                st.write(name)
                st.write(f"Rs. {price}")
                st.link_button("WhatsApp Order", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe {name} Rs. {price} wala order karna hai.")

# 1. BATIK
batik = []
for n in range(1, 15):
    batik.append((f"Batik 2720 - {n}", 3300, f"batik{n}"))
show_products("BATIK 2720 - Winter Collection - Rs. 3300", batik)
st.divider()

# 2. HANIA
hania = []
for n in range(1, 9):
    hania.append((f"Hania - {n}", 2350, f"hania{n}"))
show_products("HANIA - Plain Suit With 3D Shawl - Rs. 2350", hania)
st.divider()

# 3. BAREEZE
bareeze = []
for n in range(1, 10):
    bareeze.append((f"Bareeze - {n}", 2650, f"bareeze{n}"))
show_products("BAREEZE - Mother Collection - Rs. 2650", bareeze)
st.divider()

# 4. JACKETS
jackets = []
jackets.append(("Jacket - 1", 19000, "jacket1"))
jackets.append(("Jacket - 2", 19500, "jacket2"))
jackets.append(("Jacket - 3", 20000, "jacket3"))
jackets.append(("Jacket - 4", 22000, "jacket4"))
jackets.append(("Jacket - 5", 21000, "jacket5"))
jackets.append(("Jacket - 6", 20500, "jacket6"))
jackets.append(("Jacket - 7", 19000, "jacket7"))
jackets.append(("Jacket - 8", 21500, "jacket8"))
show_products("Original Leather Jackets - Rs. 19000 to Rs. 22000", jackets, 2)
st.divider()

# 5. FASHION - HOODIE / SWEATER / TRACK SUIT / SHAWL / KIDS
fashion = []
fashion.append(("Hoodie - Gents", 1100, "hoodie"))
fashion.append(("Sweater - Gents", 1000, "sweater"))
fashion.append(("Track Suit - Winter", 1800, "tracksuit"))
fashion.append(("Shawl - 1", 1600, "shawl1"))
fashion.append(("Shawl - 2", 1800, "shawl2"))
fashion.append(("Shawl - 3", 2100, "shawl3"))
fashion.append(("Women Hoodie", 1650, "womenhoodie"))
fashion.append(("Kids Hoodie", 1150, "kidshoodie"))
fashion.append(("Kids Sweater", 1050, "kidssweater"))
fashion.append(("Kids Jacket - 1", 1200, "kidsjacket1"))
fashion.append(("Kids Jacket - 2", 1400, "kidsjacket2"))
fashion.append(("Kids Jacket - 3", 1600, "kidsjacket3"))
show_products("Fashion - Hoodie / Sweater / Track Suit / Shawl / Kids", fashion)
st.divider()
beauty = []
beauty.append(("Lipstick", 650, "lipstick"))
beauty.append(("Foundation", 950, "foundation"))
beauty.append(("Mascara", 450, "mascara"))
beauty.append(("Eyeliner", 350, "eyeliner")
