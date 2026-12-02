import streamlit as st
import requests
import pandas as pd

API_BASE = "http://localhost:8000"

# -------------------------
# API CALLS
# -------------------------
def get_inventory(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/inventory", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def save_item(item, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/inventory/save", json=item, headers=headers)
    if r.status_code != 200:
        return None
    return r.json()

def delete_item(item_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{API_BASE}/inventory/{item_id}", headers=headers)
    return r.status_code == 200

# -------------------------
# ITEM EDITOR
# -------------------------
def item_form(existing=None):
    st.subheader("Item Editor")

    item = {}

    item["id"] = existing.get("id") if existing else None

    item["name"] = st.text_input(
        "Item Name",
        value=existing.get("name", "") if existing else ""
    )

    item["category"] = st.selectbox(
        "Category",
        ["Consumable", "Instrument", "Equipment"],
        index=["Consumable", "Instrument", "Equipment"].index(
            existing.get("category", "Consumable")
        ) if existing else 0
    )

    item["quantity"] = st.number_input(
        "Quantity in Stock",
        min_value=0,
        value=existing.get("quantity", 0) if existing else 0
    )

    item["reorder_threshold"] = st.number_input(
        "Reorder Threshold",
        min_value=0,
        value=existing.get("reorder_threshold", 0) if existing else 0
    )

    item["vendor"] = st.text_input(
        "Vendor",
        value=existing.get("vendor", "") if existing else ""
    )

    item["expiration_date"] = st.date_input(
        "Expiration Date (optional)",
        value=pd.to_datetime(existing.get("expiration_date")).date()
        if existing and existing.get("expiration_date")
        else None
    )

    item["notes"] = st.text_area(
        "Notes",
        value=existing.get("notes", "") if existing else ""
    )

    if st.button("Save Item"):
        return item

    return None

# -------------------------
# MAIN PAGE
# -------------------------
def inventory_manager_page(token):
    st.title("📦 Inventory & Supply Management")

    inventory = get_inventory(token)

    if inventory is None:
        st.error("Failed to load inventory.")
        return

    st.subheader("Current Inventory")

    selected_item = None

    df = pd.DataFrame(inventory)
    st.dataframe(df, use_container_width=True)

    for item in inventory:
        with st.expander(f"{item.get('name')} — {item.get('category')}"):
            st.write(f"**Quantity:** {item.get('quantity')}")
            st.write(f"**Reorder Threshold:** {item.get('reorder_threshold')}")
            st.write(f"**Vendor:** {item.get('vendor')}")
            st.write(f"**Expiration:** {item.get('expiration_date')}")
            st.write(f"**Notes:** {item.get('notes')}")

            if st.button(f"Edit Item {item.get('id')}", key=f"edit_{item.get('id')}"):
                selected_item = item

            if st.button(f"Delete Item {item.get('id')}", key=f"delete_{item.get('id')}"):
                if delete_item(item.get("id"), token):
                    st.success("Item deleted.")
                    st.rerun()
                else:
                    st.error("Failed to delete item.")

    st.write("---")

    st.subheader("Create or Edit Item")

    item_to_save = item_form(existing=selected_item)

    if item_to_save:
        result = save_item(item_to_save, token)
        if result is None:
            st.error("Failed to save item.")
        else:
            st.success("Item saved successfully!")
            st.rerun()

    # Back button
    if st.button("⬅️ Back to Claim Overview"):
        st.session_state["page"] = "Claim Overview"
