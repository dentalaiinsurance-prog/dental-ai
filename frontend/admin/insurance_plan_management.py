import streamlit as st
import requests

API_BASE = "http://localhost:8000"


def get_plans(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_BASE}/admin/insurance-plans", headers=headers)
    if r.status_code != 200:
        return None
    return r.json()


def create_plan(name, payer_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"name": name, "payer_id": payer_id}
    r = requests.post(f"{API_BASE}/admin/insurance-plans/create", headers=headers, json=payload)
    return r.status_code == 200


def add_coverage_rule(plan_id, code, description, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"code": code, "description": description}
    r = requests.post(f"{API_BASE}/admin/insurance-plans/{plan_id}/add-coverage", headers=headers, json=payload)
    return r.status_code == 200


def add_fee_schedule(plan_id, code, allowed_amount, token):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"code": code, "allowed_amount": allowed_amount}
    r = requests.post(f"{API_BASE}/admin/insurance-plans/{plan_id}/add-fee", headers=headers, json=payload)
    return r.status_code == 200


def toggle_plan_status(plan_id, token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.post(f"{API_BASE}/admin/insurance-plans/toggle/{plan_id}", headers=headers)
    return r.status_code == 200


def insurance_plan_management_page(token):
    st.title("Admin — Insurance Plan Management")

    st.subheader("Create Insurance Plan")

    name = st.text_input("Plan Name")
    payer_id = st.text_input("Payer ID")

    if st.button("Create Plan"):
        if create_plan(name, payer_id, token):
            st.success("Insurance plan created successfully.")
        else:
            st.error("Failed to create plan.")

    st.subheader("Existing Plans")

    plans = get_plans(token)

    if plans is None or len(plans) == 0:
        st.info("No insurance plans found.")
        return

    for plan in plans:
        status_label = "Active" if plan["active"] else "Inactive"

        with st.expander(f"{plan['name']} — {status_label}"):
            st.write(f"**Payer ID:** {plan['payer_id']}")
            st.write(f"**Created At:** {plan['created_at']}")

            # Toggle status
            if st.button(f"Toggle Status (Plan {plan['id']})", key=f"toggle_{plan['id']}"):
                if toggle_plan_status(plan["id"], token):
                    st.success("Plan status updated.")
                else:
                    st.error("Failed to update plan status.")

            st.write("---")
            st.write("### Coverage Rules")

            if len(plan.get("coverage_rules", [])) == 0:
                st.info("No coverage rules.")
            else:
                for rule in plan["coverage_rules"]:
                    st.write(f"- **{rule['code']}** — {rule['description']}")

            code_cov = st.text_input(f"Coverage Code (Plan {plan['id']})", key=f"cov_code_{plan['id']}")
            desc_cov = st.text_input(f"Coverage Description (Plan {plan['id']})", key=f"cov_desc_{plan['id']}")

            if st.button(f"Add Coverage Rule (Plan {plan['id']})", key=f"add_cov_{plan['id']}"):
                if add_coverage_rule(plan["id"], code_cov, desc_cov, token):
                    st.success("Coverage rule added.")
                else:
                    st.error("Failed to add coverage rule.")

            st.write("---")
            st.write("### Fee Schedule")

            if len(plan.get("fee_schedule", [])) == 0:
                st.info("No fee schedule entries.")
            else:
                for fee in plan["fee_schedule"]:
                    st.write(f"- **{fee['code']}** — Allowed: ${fee['allowed_amount']}")

            code_fee = st.text_input(f"Fee Code (Plan {plan['id']})", key=f"fee_code_{plan['id']}")
            allowed_fee = st.number_input(
                f"Allowed Amount (Plan {plan['id']})",
                min_value=0.0,
                step=0.01,
                key=f"fee_allowed_{plan['id']}"
            )

            if st.button(f"Add Fee Schedule Entry (Plan {plan['id']})", key=f"add_fee_{plan['id']}"):
                if add_fee_schedule(plan["id"], code_fee, allowed_fee, token):
                    st.success("Fee schedule entry added.")
                else:
                    st.error("Failed to add fee schedule entry.")
