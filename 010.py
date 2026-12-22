import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="NONGPINK IT",
    page_icon="💻"
)

#กำหนดราคาสินค้า
prices = {
    "Keyboard":500,
    "Mouse":300,
    "Headset":800
}

#แสดงหัวข้อเว็บไซต์
st.title("💻 NONGPINK IT")
st.write("ระบบขายอุปกรณ์คอมพิวเตอร์")

st.divider()

#แสดงประเภทสินค้า
st.subheader("ประเภทสินค้า")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Keyboard ⌨️")
  st.write("500 บาท")

with col2:
  st.info("Mouse 🖱️")
  st.write("300 บาท")

with col3:
  st.info("Headset 🎧")
  st.write("800 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทสินค้า",
    ["Keyboard", "Mouse", "Headset"]
)
quantity = st.number_input(
    "จำนวนสินค้า",
    min_value=1,
    max_value=10,
    value=1
)

# คำนวณราคาสินค้า
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อชิ้น:", price, "บาท")
st.write("จำนวน:", quantity, "ชิ้น")
st.subheader(f"ยอดรวม {total:,} บาท")
st.divider()
# การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name.strip() == "":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อสินค้าเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:", name)
    st.write("ประเภทสินค้า:", ticket)
    st.write("จำนวน:", quantity, "ชิ้น")
    st.write("ราคาต่อชิ้น:", price, "บาท")

    st.success(f"ยอดชำระ {total:,} บาท")
st.caption("NONGPINK IT COMPUTER SHOP")
