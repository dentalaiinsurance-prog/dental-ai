from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/cdt", tags=["CDT"])


CDT_CATEGORY_MAP = {
    # Preventive
    "D1110": "Preventive",
    "D1120": "Preventive",
    "D1206": "Preventive",
    "D1208": "Preventive",
    "D1351": "Preventive",
    "D1352": "Preventive",

    # Diagnostic
    "D0120": "Diagnostic",
    "D0140": "Diagnostic",
    "D0150": "Diagnostic",
    "D0180": "Diagnostic",
    "D0210": "Diagnostic",
    "D0220": "Diagnostic",
    "D0230": "Diagnostic",

    # Basic (Restorative, Endo, Perio)
    "D2330": "Basic",
    "D2331": "Basic",
    "D2391": "Basic",
    "D2392": "Basic",
    "D2140": "Basic",
    "D2160": "Basic",
    "D3310": "Basic",
    "D3320": "Basic",
    "D4341": "Basic",
    "D4342": "Basic",

    # Major (Crowns, Bridges, Implants)
    "D2740": "Major",
    "D2750": "Major",
    "D2790": "Major",
    "D2950": "Major",
    "D6240": "Major",
    "D6750": "Major",
    "D6010": "Major",
    "D6065": "Major",

    # Ortho
    "D8010": "Ortho",
    "D8020": "Ortho",
    "D8030": "Ortho",
    "D8080": "Ortho",
    "D8090": "Ortho",
}


class CDTResponse(BaseModel):
    cdt_code: str
    category: str


@router.get("/category/{cdt_code}", response_model=CDTResponse)
def get_cdt_category(cdt_code: str):
    code = cdt_code.strip().upper()

    if code not in CDT_CATEGORY_MAP:
        raise HTTPException(status_code=404, detail="CDT code not found in mapping")

    return CDTResponse(
        cdt_code=code,
        category=CDT_CATEGORY_MAP[code]
    )
