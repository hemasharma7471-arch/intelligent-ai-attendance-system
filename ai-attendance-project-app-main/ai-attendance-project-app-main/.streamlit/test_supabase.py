
import streamlit as st
from src.database.config import supabase

st.title("Supabase Connection Test")

try:
    response = supabase.table("teachers").select("*").limit(1).execute()

    st.success("Supabase Database Connected Successfully!")
    st.write("Teachers table is accessible.")
    st.write("Records found:", len(response.data))

except Exception as e:
    st.error("Database connection/table test failed")
    st.write(str(e))
