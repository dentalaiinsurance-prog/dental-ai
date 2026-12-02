import streamlit as st
import requests

API_BASE = "http://localhost:8000"


# --- Fetch from either backend version ---
def fetch_timeline(claim_id, token):
    headers = {"Authorization": f"Bearer {token}"}

    # Try new endpoint first
    r = requests.get(f"{API_BASE}/claims/timeline/{claim_id}", headers=headers)
    if r.status_code == 200:
        return r.json(), "new"

    # Fallback to your existing endpoint
    r = requests.get(f"{API_BASE}/claim/history?claim_id={claim_id}", headers=headers)
    if r.status_code == 200:
        return r.json(), "old"

    return None, None


def claim_timeline_merged_page(token):
    st.title("📊 Claim Timeline (Merged Version)")

    claim_id = st.text_input("Enter Claim ID")

    if not claim_id:
        return

    timeline, mode = fetch_timeline(claim_id, token)

    if timeline is None:
        st.error("Timeline not found.")
        return

    # --- Header ---
    st.subheader("Claim Overview")

    if mode == "new":
        st.write(f"**Patient:** {timeline['patient_name']}")
        st.write(f"**Provider:** {timeline['provider_name']}")
        st.write(f"**Payer:** {timeline['payer_name']}")
        st.write(f"**Created At:** {timeline['created_at']}")
    else:
        st.write(f"**Claim ID:** {claim_id}")
        st.write("Using legacy timeline format.")

    st.write("---")

    # --- Step-Based Timeline (Your Original Style) ---
    st.subheader("🟦 Step Timeline (Your Original Version)")

    if mode == "old":
        for idx, step in enumerate(timeline.get("steps", []), start=1):
            st.markdown(
                f"""
                <div style="
                    border-left: 4px solid #4A90E2;
                    padding: 10px;
                    margin-bottom: 10px;
                    background-color: #f9f9f9;
                    border-radius: 4px;
                ">
                    <h4>Step {idx}: {step.get('title', 'No Title')}</h4>
                    <p>{step.get('description', 'No Description')}</p>
                    <small>{step.get('timestamp', '')}</small>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.info("Legacy step timeline not available for this claim.")

    st.write("---")

    # --- Full Lifecycle Timeline (New Version) ---
    st.subheader("📘 Full Lifecycle Timeline")

    events = timeline.get("events", [])

    if len(events) == 0:
        st.info("No lifecycle events recorded.")
    else:
        for event in events:
            with st.expander(f"{event['timestamp']} — {event['type']}"):
                st.write(f"**Type:** {event['type']}")
                st.write(f"**Description:** {event.get('description', 'No description')}")

                if "details" in event:
                    st.write("### Details")
                    st.json(event["details"])

                if "attachments" in event and len(event["attachments"]) > 0:
                    st.write("### Attachments")
                    for att in event["attachments"]:
                        st.write(f"- {att['filename']}")

    st.write("---")

    # --- Payer Responses ---
    st.subheader("🏦 Payer Responses")

    payer_responses = timeline.get("payer_responses", [])

    if len(payer_responses) == 0:
        st.info("No payer responses yet.")
    else:
        for resp in payer_responses:
            with st.expander(f"{resp['timestamp']} — {resp['type']}"):
                st.write(f"**Message:** {resp['message']}")
                st.write(f"**Code:** {resp.get('code', 'N/A')}")

    st.write("---")

    # --- Automation Actions ---
    st.subheader("🤖 Automation Actions")

    automation_actions = timeline.get("automation_actions", [])

    if len(automation_actions) == 0:
        st.info("No automation actions yet.")
    else:
        for act in automation_actions:
            with st.expander(f"{act['timestamp']} — {act['action']}"):
                st.write(f"**Details:** {act['details']}")

    st.write("---")

    # --- Status History ---
    st.subheader("📌 Status History")

    status_history = timeline.get("status_history", [])

    if len(status_history) == 0:
        st.info("No status history available.")
    else:
        for hist in status_history:
            st.write(f"- {hist['timestamp']} — {hist['status']}")
