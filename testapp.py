import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="ROOM BOOKING",
    page_icon="🛏️"
)

#กำหนดรูปแบบห้องพัก
rooms = {
    "ที่พักติดถนนใหญ่",
    "ที่พักติดทะเล",
    "ที่พักใกล้ป่าและธรรมชาติ"
}

#กำหนดราคาห้องพัก
prices = {
    "Standard":700,
    "Deluxe":1200,
    "Suite":2000
}

#แสดงหัวข้อเว็บไซต์
st.title("🛏️ROOM BOOKING")
st.write("ระบบจองที่พักออนไลน์")

st.divider()

#แสดงรูปแบบห้องพัก
st.subheader("รูปแบบห้องพัก")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ที่พักติดถนนใหญ่")

with col2:
  st.info("ที่พักติดทะเล")

with col3:
  st.info("ที่พักใกล้ป่าและธรรมชาติ")

#แสดงประเภทห้องพัก
st.subheader("ประเภทห้องพัก")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard")
  st.write("700 บาท")

with col2:
  st.info("Deluxe")
  st.write("1200 บาท")

with col3:
  st.info("Suite")
  st.write("2000 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งจอง")
name = st.text_input("ชื่อผู้จอง")
view = st.selectbox(
    "เลือกรูปแบบห้องพัก",
    ["ที่พักติดถนนใหญ่","ที่พักติดทะเล","ที่พักใกล้ป่าและธรรมชาติ"]
)
ticket = st.selectbox(
    "เลือกประเภทห้องพัก",
    ["Standard","Deluxe","Suite"]
)
quantity = st.number_input(
    "จำนวนคืนที่เข้าพัก",
    min_value =1,
    max_value =365,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อคืน: ",price,"บาท")
st.write("จำนวน: ",quantity,"คืน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งจอง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองห้องพักเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งจอง")

    st.write("ชื่อผู้จอง:",name)
    st.write("รูปแบบที่พัก:",view)
    st.write("ประเภทห้องพัก:",ticket)
    st.write("จำนวน:",quantity,"คืน")
    st.write("ราคาต่อคืน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("ROOM BOOKING")
