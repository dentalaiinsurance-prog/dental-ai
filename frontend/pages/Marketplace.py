import streamlit as st
import requests

API_BASE = "http://localhost:8000/plugins"

# ============================================================
# LOGO MAPPING
# ============================================================

PAYER_LOGOS = {
    "delta_dental": "https://upload.wikimedia.org/wikipedia/commons/4/4e/Delta_Dental_logo.svg",
    "blue_cross": "https://upload.wikimedia.org/wikipedia/commons/1/1f/Bluecross_logo.svg",
    "medicaid": "https://upload.wikimedia.org/wikipedia/commons/0/0b/Medicaid.svg",
    "united_concordia": "https://www.unitedconcordia.com/etc/designs/unitedconcordia/clientlibs/img/logo.svg",
    "metlife": "https://upload.wikimedia.org/wikipedia/commons/6/6f/MetLife_logo.svg",
    "cigna": "https://upload.wikimedia.org/wikipedia/commons/4/4d/Cigna_logo.svg",
    "aetna": "https://upload.wikimedia.org/wikipedia/commons/5/5f/Aetna_logo.svg",
    "guardian": "https://upload.wikimedia.org/wikipedia/commons/8/8d/Guardian_Insurance_logo.svg",
    "principal": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Principal_Financial_Group_logo.svg",
    "humana": "https://upload.wikimedia.org/wikipedia/commons/3/3d/Humana_logo.svg",
    "unum": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Unum_logo.svg",
    "sunlife": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Sun_Life_Financial_logo.svg",
    "ameritas": "https://upload.wikimedia.org/wikipedia/commons/8/8b/Ameritas_logo.svg",
}

# ============================================================
# CATEGORY MAPPING
# ============================================================

PLUGIN_CATEGORIES = {
    "denial_prediction": "Denial Defense",
    "underpayment_check": "Revenue Recovery",
    "documentation_check": "Documentation Compliance",
    "appeal_template": "Appeals Automation",
    "audit_enhancement": "Audit Intelligence",
}

# ============================================================
# PRICING TIERS
# ============================================================

PRICING = {
    "Basic": "Included",
    "Pro": "$29/mo",
    "Enterprise": "$99/mo"
}

# ============================================================
# LOAD PLUGINS
# ============================================================

def load_plugins():
    try:
        response = requests.get(f"{API_BASE}/list")
        return response.json().get("plugins", {})
    except Exception:
        return {}

# ============================================================
# ENABLE / DISABLE PLUGIN
# ============================================================

def toggle_plugin(plugin_name: str, enable: bool):
    endpoint = "enable" if enable else "disable"
    try:
        requests.post(f"{API_BASE}/{endpoint}/{plugin_name}")
    except Exception:
        pass

# ============================================================
# PAGE UI
# ============================================================

st.title("🧩 Automation Marketplace")
st.caption("Choose the automation packs your practice wants to activate.")

plugins = load_plugins()

if not plugins:
    st.error("No plugins found or API unavailable.")
else:
    for plugin_name, metadata in plugins.items():

        # Card container
        with st.container():
            st.markdown("---")

            # Logo
            logo_url = PAYER_LOGOS.get(plugin_name.lower())
            if logo_url:
                st.image(logo_url, width=140)

            # Title
            st.subheader(f"🔹 {metadata.get('name', plugin_name)}")

            # Description
            st.write(metadata.get("description", "No description provided."))

            # Pricing tier
            st.write("### Pricing Tier")
            st.write(f"**{PRICING['Pro']}**")

            # Toggle switch
            enabled = metadata.get("enabled", True)
            new_state = st.toggle(
                f"Enable {metadata.get('name', plugin_name)}",
                value=enabled,
                key=f"toggle_{plugin_name}"
            )

            if new_state != enabled:
                toggle_plugin(plugin_name, new_state)
                st.success(f"{plugin_name} updated")

            # Capabilities
            st.write("### Capabilities")
            claim_steps = metadata.get("claim_steps", [])

            for step in claim_steps:
                category = None
                for key, label in PLUGIN_CATEGORIES.items():
                    if key in step:
                        category = label
                        break

                st.write(f"- **{category or 'General'}** — {step}")

            st.markdown("---")
