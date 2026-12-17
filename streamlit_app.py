import streamlit as st
import os
st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("Adil Fashion & Beauty Hub")
st.write("Fashion - Beauty - Skincare | Cash on Delivery | All Pakistan")
WHATSAPP_NUMBER = "923390092428"
st.link_button(" WhatsApp par Order Karo - 03390092428", f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe order karna hai.")
st.divider()
def find_pic(base):
    for ext in [".jpg.jpeg.jpeg", ".jpg.jpeg", ".jpg", ".jpeg", ".png", ".webp"]:
        if os.path.exists(base + ext):
            return base + ext
    for f in os.listdir("."):
        if f.lower().startswith(base.lower()):
            return f
    return None
def show_products(title, items, cols_n=3):
    st.subheader(title)
    for i in range(0, len(items), cols_n):
        cols = st.columns(cols_n)
        for j in range(len(items[i:i+cols_n])):
            item = items[i:i+cols_n][j]
            code = item[0]
            name = item[1]
            price = item[2]
            base = item[3]
            with cols[j]:
                img = find_pic(base) if base else None
                if img:
                    st.image(img, use_container_width=True)
                st.write("Code: " + code)
                st.write(name)
                st.write("Rs. " + str(price))
                st.link_button("WhatsApp Order - " + code, f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Code {code} - {name} Rs. {price} wala order karna hai. Maine website par iski pic dekhi hai - https://adilfashion-beauty.streamlit.app")
batik = []
for n in range(1, 15):
    code = "P-" + str(n).zfill(2)
    batik.append([code, "Batik 2720 - " + str(n), 3300, "batik" + str(n)])
show_products("BATIK 2720 - Winter Collection - Rs. 3300", batik)
st.divider()
hania = []
for n in range(1, 9):
    code = "P-" + str(14 + n).zfill(2)
    hania.append([code, "Hania - " + str(n), 2350, "hania" + str(n)])
show_products("HANIA - Plain Suit With 3D Shawl - Rs. 2350", hania)
st.divider()
bareeze = []
for n in range(1, 10):
    code = "P-" + str(22 + n).zfill(2)
    bareeze.append([code, "Bareeze - " + str(n), 2650, "bareeze" + str(n)])
show_products("BAREEZE - Mother Collection - Rs. 2650", bareeze)
st.divider()
jackets = [["P-32", "Jacket - 1", 19000, "jacket1"], ["P-33", "Jacket - 2", 19500, "jacket2"], ["P-34", "Jacket - 3", 20000, "jacket3"], ["P-35", "Jacket - 4", 22000, "jacket4"], ["P-36", "Jacket - 5", 21000, "jacket5"], ["P-37", "Jacket - 6", 20500, "jacket6"], ["P-38", "Jacket - 7", 19000, "jacket7"], ["P-39", "Jacket - 8", 21500, "jacket8"]]
show_products("Original Leather Jackets - Rs. 19000 to Rs. 22000", jackets, 2)
st.divider()

fashion = [["P-40", "Hoodie - Gents", 1100, "hoodie"], ["P-41", "Sweater - Gents", 1000, "sweater"], ["P-42", "Track Suit - Winter", 1800, "tracksuit"], ["P-43", "Shawl - 1", 1600, "shawl1"], ["P-44", "Shawl - 2", 1800, "shawl2"], ["P-45", "Shawl - 3", 2100, "shawl3"], ["P-46", "Women Hoodie", 1650, "womenhoodie"], ["P-47", "Kids Hoodie", 1150, "kidshoodie"], ["P-48", "Kids Sweater", 1050, "kidssweater"], ["P-49", "Kids Jacket - 1", 1200, "kidsjacket1"], ["P-50", "Kids Jacket - 2", 1400, "kidsjacket2"], ["P-51", "Kids Jacket - 3", 1600, "kidsjacket3"]]
show_products("Fashion - Hoodie / Sweater / Track Suit / Shawl / Kids", fashion)
st.divider()
beauty = [["P-52", "Lipstick", 650, "lipstick"], ["P-53", "Foundation", 950, "foundation"], ["P-54", "Mascara", 450, "mascara"], ["P-55", "Eyeliner", 350, "eyeliner"], ["P-56", "Blush On", 450, "blush"], ["P-57", "Makeup Brush Set", 500, "brushset"]]
show_products("Beauty Products", beauty)
st.divider()
care = [["P-58", "Face Wash", 799, "facewash"], ["P-59", "Face Serum", 950, "faceserum"], ["P-60", "Moisturizer Cream", 1850, "moisturizer"], ["P-61", "Sun Cream", 1000, "suncream"], ["P-62", "Face Mask", 1050, "facemask"], ["P-63", "Body Lotion", 1950, "bodylotion"]]
show_products("Care Products", care)
st.divider()
hair = [["P-64", "Hair Oil", 550, "hairoil"], ["P-65", "Hair Straightener", 1200, "straightener"], ["P-66", "Hair Dryer", 2350, "hairdryer"]]
show_products("Hair Products", hair)
st.divider()
night = [["P-67", "Elara Night Maxi", 2000, "elara"]]
show_products("Nightwear - Elara Night Maxi - Rs. 2000", night)
st.divider()
st.subheader("Baqi Tamam Products - Sab Kuch Yahan Hai - Code Ke Saath")
all_files = [f for f in os.listdir(".") if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
used = ["batik", "hania", "bareeze", "jacket", "hoodie", "sweater", "tracksuit", "shawl", "womenhoodie", "kidshoodie", "kidssweater", "kidsjacket", "lipstick", "foundation", "mascara", "eyeliner", "blush", "brushset", "facewash", "faceserum", "moisturizer", "suncream", "facemask", "bodylotion", "hairoil", "straightener", "hairdryer", "elara"]
old_files = []
for f in all_files:
    low = f.lower()
    skip = False
    for u in used:
        if low.startswith(u):
            skip = True
    if not skip:
        old_files.append(f)
old_files = sorted(old_files)
for i in range(0, len(old_files), 3):
    cols = st.columns(3)
    for j in range(len(old_files[i:i+3])):
        img = old_files[i:i+3][j]
        idx = i + j
        code = "P-" + str(68 + idx).zfill(2)
        with cols[j]:
            st.image(img, use_container_width=True)
            st.write("Code: " + code)
            st.write("Product " + str(idx+1))
            st.write("Price ke liye WhatsApp karein")
            st.link_button("WhatsApp Order - " + code, f"https://wa.me/{WHATSAPP_NUMBER}?text=Assalam o Alaikum! Mujhe Code {code} wala order karna hai. Maine website par iski pic dekhi hai - https://adilfashion-beauty.streamlit.app")
st.divider()
st.write("WhatsApp: 03390092428 | Website: https://adilfashion-beauty.streamlit.app")

# --- Combo Deal Winter Sale - 8 Pics ---
import glob
st.write("---")
st.write("## Combo Deal Winter Sale Offer 🎉")
st.write("### Junaid Jamshed Bundle")
st.write("Premium Men's Unstitched Suit + Elegant Wool Shawl + Premium Gift-Style Packaging")
st.write("~~Rs. 6,000~~  **NOW ONLY Rs. 2,950**")
st.write("Delivery Charges alag hain")
st.link_button("WhatsApp par Order karein - Combo Deal Rs 2950", "https://wa.me/923390092428?text=Assalam%20o%20Alaikum,%20mujhe%20Combo%20Deal%20Junaid%20Jamshed%20Bundle%20Rs%202950%20wala%20chahiye")

combo_pics = []
for i in range(1, 9):
    found = glob.glob(f"combo{i}*")
    if found:
        combo_pics.append(found[0])

cols = st.columns(2)
for i, pic in enumerate(combo_pics):
    with cols[i % 2]:
        try:
            st.image(pic, use_container_width=True)
        except:
            pass
st.link_button("WhatsApp par Order karein - Combo Deal Rs 2950", "https://wa.me/923390092428?text=Assalam%20o%20Alaikum,%20mujhe%20Combo%20Deal%20Junaid%20Jamshed%20Bundle%20Rs%202950%20wala%20chahiy
