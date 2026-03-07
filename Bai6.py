import streamlit as st
import time

st.title("Bài 6")
name = st.text_input("Hãy nhập tên của bạn")
if st.button("Xác nhận") :
    st.write("Chào bạn : ",name)

st.button("Click me bro",1)
st.button("Trust me bro",2)

st.progress(30)
progressBar = st.progress(0)

for i in range(100):
    time.sleep(0.05)
    progressBar.progress(i +1)

if st.button("Xuất hiện bong bóng"):
    st.ballons()
st.write('im here')