import streamlit as st
import requests

st.set_page_config(page_title="AI Art Generator", page_icon="🎨")
st.title("🎨 AI Image Generator")

# ส่วนรับคำสั่ง
prompt = st.text_input("อธิบายรูปภาพที่อยากได้ (ภาษาอังกฤษ):", "A cute cat wearing a spacesuit, cinematic lighting")

if st.button("Generate Image"):
    if prompt:
        with st.spinner("กำลังวาดภาพ..."):
            # ดึงภาพจาก API ของ Pollinations.ai
            image_url = f"https://image.pollinations.ai/prompt/{prompt.replace(' ', '%20')}?width=1024&height=1024&nologo=true"
            
            # แสดงรูปภาพ
            st.image(image_url, caption=f"ผลลัพธ์: {prompt}", use_container_width=True)
            
            # เพิ่มปุ่มดาวน์โหลด
            st.write(f"[คลิกขวาที่รูปเพื่อบันทึก หรือกดเปิดลิงก์นี้เพื่อดูรูปเต็ม]({image_url})")
    else:
        st.warning("กรุณาพิมพ์ข้อความก่อนครับ")