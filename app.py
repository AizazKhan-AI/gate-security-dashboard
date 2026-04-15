import streamlit as st
import datetime
import gspread
from oauth2client.service_account import ServiceAccountCredentials

import json

# ==========================================
# 1. GOOGLE SHEETS CONNECTION (CLOUD SAFE)
# ==========================================
def connect_to_sheets():
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    
    # Securely load the JSON data from Streamlit Secrets instead of a local file
    creds_dict = json.loads(st.secrets["gcp_service_account"])
    creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
    
    client = gspread.authorize(creds)
    sheet = client.open("University Gate Security Logs").sheet1
    return sheet

# ==========================================
# 2. WEB APP UI
# ==========================================
st.set_page_config(page_title="University Gate Security", page_icon="🛡️", layout="centered")

st.title("🛡️ Smart Gate Security Dashboard")
st.write("Welcome to the Admin Panel. Use this interface to register temporary guest vehicles.")

st.divider()

st.subheader("Add Guest Vehicle")
# The text input automatically makes everything uppercase and removes spaces
guest_plate = st.text_input("Enter License Plate Number (e.g., ABC1234):").upper().replace(" ", "")

if st.button("Authorize Guest"):
    if len(guest_plate) >= 3:
        try:
            with st.spinner("Syncing to Cloud Database..."):
                # 1. Connect to Database
                sheet = connect_to_sheets()
                
                # 2. Get Time
                now = datetime.datetime.now()
                date_str = now.strftime("%Y-%m-%d")
                time_str = now.strftime("%H:%M:%S")
                
                # 3. Write to Google Sheets
                new_row = [date_str, time_str, guest_plate, "GUEST AUTHORIZED"]
                sheet.append_row(new_row)
                
            st.success(f"✅ Success! Vehicle {guest_plate} is now authorized in the Cloud Database.")
            st.balloons() # Adds a fun little animation for a successful registration!
            
        except Exception as e:
            st.error(f"⚠️ Connection Error: {e}")
    else:
        st.error("⚠️ Please enter a valid license plate (at least 3 characters).")