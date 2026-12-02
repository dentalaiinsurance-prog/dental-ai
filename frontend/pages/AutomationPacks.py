import streamlit as st
import requests

API_BASE = "http://localhost:8000/packs"


# ============================================================
# LOAD PACKS
# ============================================================

def load_packs():
    try:
        response = requests.get(f"{API_BASE}/list")
        return response.json().get("packs", {})
    except Exception:
        return {}


# ============================================================
# ENABLE / DISABLE PACK
# ============================================================

def toggle_pack(pack_id: str, enable: bool):
    endpoint = "enable" if enable else "disable"
    try:
        requests.post(f"{API_BASE}/{endpoint}/{pack_id}")
    except Exception:
        pass


# ============================================================
# PAGE UI
# ============================================================

st.title("📦 Automation Packs")
st.caption("Bundle automation features into powerful subscription packs.")

packs = load_packs()

if not packs:
    st.error("No automation packs found.")
else:
    for pack_id, pack in packs.items():
        with st.container():
            st.markdown("---")

            st.subheader(f"📦 {pack['name']}")
            st.write(pack["description"])
            st.write(f"**Price:** {pack['price']}")

            enabled = st.toggle(
                f"Enable {pack['name']}",
                key=f"toggle_pack_{pack_id}"
            )

            if enabled:
                toggle_pack(pack_id, True)
                st.success(f"{pack['name']} enabled")
            else:
                toggle_pack(pack_id, False)
                st.warning(f"{pack['name']} disabled")

            st.write("### Included Plugins")
            for plugin in pack["plugins"]:
                st.write(f"- {plugin}")

            st.markdown("---")
