import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

st.title("🚀 Streamlit Reference App")

st.write("App Name:", os.getenv("APP_NAME"))
st.write("Debug Mode:", os.getenv("DEBUG"))
st.write("Secret Key:", os.getenv("MY_SECRET_KEY"))

st.success("App loaded successfully!")
