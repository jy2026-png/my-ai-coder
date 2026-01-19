import streamlit as st
import google.generativeai as genai


API_KEY = "AIzaSyDKuu6xEzx1vOP4A1h55C0FnYj59gJADqg"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-flash-latest')


st.set_page_config(page_title="Jesrel AI Coder Pro", page_icon="⚡", layout="centered")


st.markdown(f"""
<style>
    /* Background na may Moving Gradient Look */
    .stApp {{
        background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #000000);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
        color: white;
    }}
    @keyframes gradient {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}
    
    /* Chat Bubble Styles */
    .stChatMessage {{
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }}
    
    /* Glow effect sa Title */
    .main-title {{
        font-size: 50px;
        font-weight: bold;
        text-align: center;
        background: -webkit-linear-gradient(#eee, #333);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0px 10px 20px rgba(0,255,255,0.3);
    }}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712027.png", width=100)
    st.title("Jesrel AI Settings")
    st.markdown("---")
    st.subheader("🚀 Quick Actions")
    if st.button("✨ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.write("👨‍💻 Developed by: **Jesrel**")
    st.write("Status: **System Optimized** 🟢")


st.markdown("<h1 class='main-title'>PRO AI CODER</h1>", unsafe_allow_html=True)
st.caption("🚀 Input your request below and watch the magic happen.")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Anong project ang gagawin natin today?"):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)


    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            with st.spinner("🧠 Analyzing and Generating Code..."):

                system_prompt = f"Expert Developer Mode: {prompt}. Provide direct code and concise explanation."
                response = model.generate_content(system_prompt)
                full_response = response.text
                
            st.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Error: {e}")