import streamlit as st

st.title("🛒 แอปพลิเคชันคำนวณราคา VAT 7%")

price = st.number_input("กรอกราคาสินค้า (บาท):", min_value=0.0, value=0.0)

vat = price * 0.07
net_price = price + vat

st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): **{vat:.2f} บาท**")
st.header(f"• ราคาสุทธิ: {net_price:.2f} บาท")

st.divider()
st.write("ชื่อ น.ส. รวิพร คำวงศ์ษา เลขที่ 12  ม.4/5")
