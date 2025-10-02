import streamlit as st
import pandas as pd
import os
from datetime import datetime, timedelta

# File to store journal entries
JOURNAL_FILE = "journal.csv"

# Load existing journals
def load_journal():
    if os.path.exists(JOURNAL_FILE):
        return pd.read_csv(JOURNAL_FILE, parse_dates=["timestamp"])
    else:
        return pd.DataFrame(columns=["timestamp", "entry"])

# Save a new journal entry
def save_journal(entry_text):
    df = load_journal()
    new_entry = pd.DataFrame([{"timestamp": datetime.now(), "entry": entry_text}])
    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(JOURNAL_FILE, index=False)

# Detect most common journaling time (average hour)
def detect_preferred_time(df):
    if df.empty:
        return None
    hours = df["timestamp"].dt.hour
    avg_hour = int(hours.mean())
    return avg_hour

# App layout
st.set_page_config(page_title="Daily Journal", page_icon="📝")

st.title("📝 Daily Journal")

df = load_journal()

# Show reminder
preferred_hour = detect_preferred_time(df)
now = datetime.now()

if preferred_hour is not None:
    reminder_time = now.replace(hour=preferred_hour, minute=0, second=0, microsecond=0)
    if abs((now - reminder_time).total_seconds()) < 3600:  # within 1 hour
        st.info(f"⏰ It's around your usual journaling time ({preferred_hour}:00). Don't forget to write!")

# Journal entry form
st.subheader("I love to hear about your day!")
entry_text = st.text_area("What's on your mind today?", height=150)

if st.button("Save Entry"):
    if entry_text.strip() != "":
        save_journal(entry_text.strip())
        st.success("✅ Your journal entry has been saved!")
    else:
        st.warning("⚠️ Please write something before saving.")

# Display past entries
st.subheader("📖 Previous Entries")
if df.empty:
    st.write("No entries yet. Start journaling today!")
else:
    for _, row in df.sort_values(by="timestamp", ascending=False).iterrows():
        st.markdown(f"**{row['timestamp'].strftime('%Y-%m-%d %H:%M')}**")
        st.write(row['entry'])
        st.markdown("---")


