import streamlit as st
import sqlite3
import pandas as pd

# ---------------------------
# Database Setup
# ---------------------------
conn = sqlite3.connect("ironlady_leads.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    program_interest TEXT,
    status TEXT
)
""")
conn.commit()

# ---------------------------
# Helper Functions (CRUD)
# ---------------------------
def add_lead(name, email, program, status):
    cursor.execute(
        "INSERT INTO leads (name, email, program_interest, status) VALUES (?, ?, ?, ?)",
        (name, email, program, status)
    )
    conn.commit()

def get_leads():
    return pd.read_sql("SELECT * FROM leads", conn)

def update_lead_status(lead_id, status):
    cursor.execute(
        "UPDATE leads SET status = ? WHERE id = ?",
        (status, lead_id)
    )
    conn.commit()

def delete_lead(lead_id):
    cursor.execute("DELETE FROM leads WHERE id = ?", (lead_id,))
    conn.commit()

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="Iron Lady Lead Management", layout="centered")

st.title("📋 Iron Lady Internal Lead Management System")
st.caption("Internal automation tool to manage student enquiries efficiently.")

st.subheader("➕ Add New Lead")
name = st.text_input("Student Name")
email = st.text_input("Email")
program = st.selectbox(
    "Program Interested In",
    [
        "Career Launch Program",
        "Tech Foundation Program",
        "Career Confidence Bootcamp",
        "Restart Her Career Program"
    ]
)
status = st.selectbox("Lead Status", ["New", "Contacted", "Enrolled", "Dropped"])

if st.button("Add Lead"):
    if name and email:
        add_lead(name, email, program, status)
        st.success("Lead added successfully.")
    else:
        st.warning("Please enter name and email.")

st.divider()

st.subheader("📊 View & Manage Leads")
leads_df = get_leads()
st.dataframe(leads_df, use_container_width=True)

st.subheader("✏ Update Lead Status")
lead_ids = leads_df["id"].tolist()

if lead_ids:
    selected_id = st.selectbox("Select Lead ID", lead_ids)
    new_status = st.selectbox(
        "Update Status To",
        ["New", "Contacted", "Enrolled", "Dropped"]
    )

    if st.button("Update Status"):
        update_lead_status(selected_id, new_status)
        st.success("Lead status updated.")

st.subheader("🗑 Delete Lead")
if lead_ids:
    delete_id = st.selectbox("Select Lead ID to Delete", lead_ids, key="delete")

    if st.button("Delete Lead"):
        delete_lead(delete_id)
        st.success("Lead deleted successfully.")
