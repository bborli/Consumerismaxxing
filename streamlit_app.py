
import time
start_time = time.time()

import requests
import streamlit as st
from bs4 import BeautifulSoup

st.title(":material/shopping_cart: Price Tracker", anchor=False)
st.caption("All items · Wishlist")

urls = [
    "https://easypc.com.ph/collections/motherboard/products/msi-b550m-a-pro-socket-am4-ddr4-motherboard",
    "https://easypc.com.ph/collections/motherboard/products/asus-prime-b550m-k-argb-socket-am4-ddr4-motherboard",
    "https://easypc.com.ph/collections/processor-amd/products/amd-ryzen-7-5700x-socket-am4-3-4ghz-processor-with-amd-wraith-stealth-cooler-mpk",
    
]


@st.cache_data(ttl=600)
def get_product_data(urls):
    items = []
    for url in urls:
        response = requests.get(url, headers={'accept-language': 'en-US'}, timeout=10)
        
        soup = BeautifulSoup(response.text, 'html.parser')

        items.append({
            "Store": "EasyPC",
            "Product Name": soup.select('h1.page-heading')[0].text,
            "Price": soup.select('span.price-sale')[0].text,
            "Availability": soup.select('span.stock')[0].text,
            "Link": url
        })
    return items

st.table(get_product_data(tuple(urls)), hide_index=True)

end_time = time.time()
st.write("Execution time:", end_time - start_time, "seconds")