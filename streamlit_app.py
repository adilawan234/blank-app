import streamlit as st
import os

st.set_page_config(page_title="Adil Fashion & Beauty Hub", layout="wide")
st.title("✨ Adil Fashion & Beauty Hub")
st.write("Fashion • Beauty • Skincare | Cash on Delivery | All Pakistan Delivery")

# Jo pics GitHub me upload hui hain, wo sab dikhao - naam se farq nahi
files = [f for f in os.listdir(".") if f.lower().endswith((".jpg",".jpeg",".png",".webp"))]
files = sorted(files)
st.write(f"{len(files)} products mile")

names = ["Teal Blue Suit","Thermal Set","Cape Shawl","Men Tracksuit","Kids Sweater","Fur Jacket","Chicago Sweatshirt","Navy Hoodie","Lipstick","Foundation","Eyeliner","Mascara","Blush Stick","Brush Set","Sponges","Face Wash","Serum","【entity-NIVEA¦canonical_name=NIVEA】 Lotion","Sunscreen","Clay Mask","Hair Oil","Straightener","Hair Dryer","Night Maxi Red","Night Maxi Pink","Co-ord Set"]
prices = [2500,1499,1299,1999,999,2199,1599,1499,899,1299,699,599,799,1199,499,899,1399,1499,999,1099,1199,2299,1899,1799,1799,1699]

for i in range(0, len(files), 3):
    cols = st.columns(3)
    for j, img in enumerate(files[i:i+3]):
        idx = i + j
        name = names[idx] if idx < len(names) else f"Product {idx+1}"
        price = prices[idx] if idx < len(prices) else 999
        with cols[j]:
            st.image(img, use_container_width=True)
            st.write(f"**{name}**")
            st.write(f"**Rs. {price}**")
            st.button(f"Order - {name}", key=f"b{idx}")

st.divider()
st.write("Order: WhatsApp par naam + address bhejo, Cash on Delivery par parcel milega.")
