import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")

st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

products = [
 ("Teal Blue 3-Piece Suit", "Women Fashion", 2500, "images/1_teal_suit.webp"),
 ("Women's Thermal Set", "Winter Wear", 1499, "images/2_thermal_set.webp"),
 ("Women's Cape Shawl", "Winter Wear", 1299, "images/3_cape_shawl.webp"),
 ("Men's Brown Tracksuit", "Men Fashion", 1999, "images/4_mens_tracksuit.webp"),
 ("Kids High-Neck Sweater", "Kids Wear", 999, "images/5_kids_sweater.webp"),
 ("White Fur Hooded Jacket", "Winter Wear", 2199, "images/6_fur_jacket.webp"),
 ("Chicago 23 Sweatshirt", "Men Fashion", 1599, "images/7_chicago_sweatshirt.webp"),
 ("Navy Blue Plain Hoodie", "Men Fashion", 1499, "images/8_navy_hoodie.webp"),
 ("Lipstick Shade Collection", "Beauty", 899, "images/9_lipstick.webp"),
 ("SUNISA Cushion Foundation", "Beauty", 1299, "images/10_sunisa_foundation.webp"),
 ("Glitter Eyeliner", "Beauty", 699, "images/11_glitter_eyeliner.webp"),
 ("Clear Gel Mascara", "Beauty", 599, "images/12_gel_mascara.webp"),
 ("Blush Stick - 3 Shades", "Beauty", 799, "images/13_blush_stick.webp"),
 ("13 Pcs Makeup Brush Set", "Beauty", 1199, "images/14_brush_set.webp"),
 ("Beauty Blender Sponges", "Beauty", 499, "images/15_beauty_sponges.webp"),
 ("BioAqua Face Wash", "Skincare", 899, "images/16_bioaqua_facewash.webp"),
 ("Dragon Blood Serum", "Skincare", 1399, "images/17_dragon_serum.webp"),
 ("【entity-NIVEA¦canonical_name=NIVEA】 Lotion + Soft Cream", "Skincare", 1499, "images/18_nivea_lotion.webp"),
 ("Disaar Sunscreen SPF 90+", "Skincare", 999, "images/19_disaar_sunscreen.webp"),
 ("Clay Face Mask - Pack of 4", "Skincare", 1099, "images/20_clay_mask.webp"),
 ("Ginger + Onion Hair Oil", "Hair Care", 1199, "images/21_onion_hair_oil.webp"),
 ("NOVA Straightener + Curler", "Hair Tools", 2299, "images/22_nova_straightener.webp"),
 ("Black Hair Dryer", "Hair Tools", 1899, "images/23_hair_dryer.webp"),
 ("Elara Night Maxi - Red", "Nightwear", 1799, "images/24_night_maxi_red.webp"),
 ("Elara Night Maxi - Pink", "Nightwear", 1799, "images/25_night_maxi_pink.webp"),
 ("Women's Co-ord Shorts Set", "Women Fashion", 1699, "images/26_coord_shorts_set.webp"),
]

cats = ["All"] + sorted(list(set(p[1] for p in products)))
choice = st.selectbox("Category:", cats)
search = st.text_input("Search:")

filtered = [p for p in products if (choice=="All" or p[1]==choice) and search.lower() in p[0].lower()]
st.write(f"{len(filtered)} products")

for i in range(0, len(filtered), 3):
    cols = st.columns(3)
    for j, (name, cat, price, img) in enumerate(filtered[i:i+3]):
        with cols[j]:
            if os.path.exists(img):
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Pic nahi mili: {img}")
            st.write(f"**{name}**")
            st.write(cat)
            st.write(f"**Rs. {price}**")
            st.button(f"Order - {name}", key=f"b{i}{j}")

st.divider()
st.write("Order: Product pasand karo, WhatsApp par naam + address bhejo, Cash on Delivery par parcel milega.")
