import json

def build_resubmission_packet(claim, eob, era, appeal_letter, ledger):
    packet = {
        "claim_number": claim.get("claim_number"),
        "patient": claim.get("patient"),
        "provider": claim.get("provider"),
        "procedures": claim.get("procedures"),
        "total_charge": claim.get("total_charge"),

        "eob": eob,
        "era": era,
        "appeal_letter": appeal_letter,
        "ledger_snapshot": ledger,

        "packet_summary": f"Resubmission packet for claim {claim.get('claim_number')}"
    }

    return packet
