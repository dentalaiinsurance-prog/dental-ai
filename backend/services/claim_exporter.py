import os

def generate_837d_export(claim_json, output_name="claim_837d.txt"):
    segments = []

    # Header
    segments.append("ISA*00*          *00*          *ZZ*SENDERID      *ZZ*RECEIVERID    *230101*1253*^*00501*000000905*0*T*:~")
    segments.append("GS*HC*SENDERID*RECEIVERID*20230101*1253*1*X*005010X224A2~")
    segments.append("ST*837*0001*005010X224A2~")

    # Patient
    patient = claim_json.get("patient", {})
    segments.append(f"NM1*QC*1*{patient.get('last_name','')}*{patient.get('first_name','')}****MI*{patient.get('subscriber_id','')}~")

    # Provider
    provider = claim_json.get("provider", {})
    segments.append(f"NM1*82*1*{provider.get('last_name','')}*{provider.get('first_name','')}****XX*{provider.get('npi','')}~")

    # Procedures
    for proc in claim_json.get("procedures", []):
        segments.append(f"SV3*AD:{proc['cdt_code']}*{proc['fee']}~")

    # Footer
    segments.append("SE*23*0001~")
    segments.append("GE*1*1~")
    segments.append("ISA*1*1~")

    # Save file
    output_path = os.path.join(os.path.expanduser("~/Documents"), output_name)
    with open(output_path, "w") as f:
        f.write("\n".join(segments))

    return output_path
