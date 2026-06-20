import streamlit as st
from google import genai

# ---- SÜNİ İNTELLEKTİN QURAŞDIRILMASI ----
# Aşağıdakı dırnaq işarələrinin arasına API açarını qoy
API_KEY = "AQ.Ab8RN6LB4AhbjuAdAYJYcYAhLYYUiYzf0ROyyrci0F7pMMXwjg"

client = genai.Client(api_key=API_KEY)

# ---- PROQRAMIN PƏNCƏRƏ VƏ DİZAYN AYARLARI ----
st.set_page_config(page_title="Mənim Şəxsi AI Köməkçim", page_icon="🤖", layout="centered")
st.title("BRO")
st.write("Mənə istədiyiniz sualı verə bilərsiniz!")

# Çat yaddaşını (History) formalaşdırmaq
if "messages" not in st.session_state:
    st.session_state.messages = []

# Əvvəlki mesajları ekranda göstərmək
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ---- İSTİFADƏÇİDƏN SUAL ALMAQ ----
user_input = st.chat_input("Bura yazın...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Düşünürəm..."):
            try:
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=user_input,
                )
                ai_response = response.text
                st.write(ai_response)
                st.session_state.messages.append({"role": "assistant", "content": ai_response})
            except Exception as e:
                st.error(f"Xəta baş verdi: {e}")