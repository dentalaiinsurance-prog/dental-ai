import streamlit as st
import requests
import pandas as pd

# EOB Viewer Page
def show_eob_view():
    st.title("EOB Viewer")

    # Upload EOB PDF
    uploaded_file = st.file_uploader("Upload EOB PDF", type=["pdf"])
    if uploaded_file:
        st.info("Processing EOB file...")
        files = {"file": uploaded_file.getvalue()}
        response = requests.post("http://127.0.0.1:8000/extract_eob", files=files)

        if response.status_code == 200:
            data = response.json()
            st.success("EOB extracted successfully!")

            # Display summary
            st.subheader("Claim Summary")
            st.write(f"**Claim ID:** {data.get('claim_id', 'N/A')}")
            st.write(f"**Patient:** {data.get('patient_name', 'N/A')}")
            st.write(f"**Total Charged:** ${data.get('total_charged', 'N/A')}")
            st.write(f"**Total Paid:** ${data.get('total_paid', 'N/A')}")
            st.write(f"**Status:** {data.get('status', 'N/A')}")

            # Display timeline
            st.subheader("Claim Timeline")
            events = data.get("timeline", [])
            if events:
                for event in events:
                    st.markdown(f"- **{event['event']}** — {event['date']}")
            else:
                st.warning("No timeline events found.")

            # Display detailed table
            st.subheader("Line Items")
            line_items = data.get("line_items", [])
            if line_items:
                df = pd.DataFrame(line_items)
                st.dataframe(df)
            else:
                st.warning("No line items found.")
        else:
            st.error(f"Error extracting EOB: {response.text}")
