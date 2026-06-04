import streamlit as st
import requests

WEBHOOK_URL = "https://hemanth-maddala.app.n8n.cloud/webhook/ai-newsletter"

st.title("📰 AI Newsletter Generator")

name = st.text_input("Enter your name")
email = st.text_input("Enter your email")

mode = st.radio(
    "Choose action",
    ["Preview Newsletter", "Send PDF to Email"]
)

preview_flag = True if mode == "Preview Newsletter" else False

if st.button("Generate Newsletter 🚀"):

    if not name or not email:
        st.error("Please enter all fields")
    else:

        payload = {
            "name": name,
            "email": email,
            "preview": preview_flag
        }

        response = requests.post(WEBHOOK_URL, json=payload)

        st.success("✅ Request sent!")

        # ✅ PREVIEW MODE
        if preview_flag:
            html_content = response.text   # 🔥 FIX HERE

            st.markdown("## 📄 Preview")

            st.components.v1.html(
                html_content,
                height=800,
                scrolling=True
            )

        # ✅ EMAIL MODE
        else:
            st.info("📩 PDF sent to your email!")