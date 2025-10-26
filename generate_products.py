#!/usr/bin/env python3
"""
Generate a realistic Hi-Fi product dataset with long technical descriptions.
Each record includes: id, sku, title, description, category, manufactured_from, manufactured_to
"""

import json
import os
import time
from dotenv import load_dotenv
from openai import OpenAI
from typing import List, Dict, Tuple

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -------------------------------------------------------------------------
# Real historical models (30 per category) with approximate manufacture years
# -------------------------------------------------------------------------

REAL_MODELS: Dict[str, List[Tuple[str, int, int]]] = {
    "turntable": [
        ("Technics SL-1200MK2", 1979, 2007), ("Technics SL-1210", 1996, 2010),
        ("Thorens TD-160", 1972, 1983), ("Dual 701", 1973, 1978),
        ("Linn Sondek LP12", 1973, 2024), ("Rega Planar 3", 1977, 2024),
        ("Pioneer PL-530", 1976, 1978), ("Pioneer PLX-1000", 2014, 2024),
        ("Denon DP-59L", 1981, 1986), ("Denon DP-300F", 2006, 2024),
        ("Marantz TT-15S1", 2004, 2024), ("Sony PS-X70", 1978, 1981),
        ("Yamaha GT-2000", 1982, 1986), ("Garrard 401", 1964, 1976),
        ("Garrard 301", 1953, 1965), ("Clearaudio Concept", 2010, 2024),
        ("Pro-Ject Debut Carbon", 2012, 2024), ("Audio-Technica AT-LP120XUSB", 2019, 2024),
        ("VPI Scout", 2002, 2018), ("Technics SL-10", 1979, 1983),
        ("Technics SL-1000R", 2018, 2024), ("Micro Seiki DD-40", 1978, 1983),
        ("Luxman PD-444", 1978, 1983), ("EMT 930st", 1956, 1976),
        ("EMT 948", 1976, 1990), ("Kenwood KD-550", 1978, 1982),
        ("Denon DP-47F", 1985, 1989), ("Hitachi HT-550", 1979, 1983),
        ("Philips GA-212", 1972, 1976), ("Rotel RP-855", 1989, 1994)
    ],
    "amplifier": [
        ("NAD 3020", 1978, 1983), ("Marantz PM-80", 1984, 1989), ("Yamaha A-S1000", 2002, 2008),
        ("Sansui AU-717", 1977, 1980), ("Kenwood KA-9100", 1976, 1979),
        ("Luxman L-505u", 2008, 2015), ("Pioneer SA-9800", 1979, 1981),
        ("Rotel RA-820BX", 1987, 1990), ("Denon PMA-2000R", 1995, 2000),
        ("Onkyo A-9070", 2012, 2020), ("Accuphase E-202", 1974, 1977),
        ("Accuphase E-480", 2018, 2024), ("Cambridge Audio A500", 1999, 2002),
        ("Arcam A85", 2001, 2004), ("Musical Fidelity A1", 1984, 1988),
        ("Rega Brio", 1991, 2024), ("Sony TA-F808ES", 1991, 1994),
        ("Technics SU-V900", 1988, 1992), ("Creek 4040", 1982, 1985),
        ("Exposure 2010S", 2005, 2011), ("NAD C 320BEE", 2002, 2006),
        ("Yamaha A-1000", 1983, 1986), ("Sansui AU-999", 1971, 1973),
        ("Marantz PM-6006", 2016, 2024), ("Denon PMA-1600NE", 2016, 2024),
        ("Onkyo A-9010", 2014, 2019), ("Rotel RA-1572", 2017, 2024),
        ("Luxman L-590AXII", 2014, 2024), ("Cambridge CXA81", 2019, 2024),
        ("Accuphase E-406", 1996, 2001)
    ],
    "tape_deck": [
        ("Nakamichi Dragon", 1982, 1994), ("Nakamichi CR-7E", 1986, 1993),
        ("Pioneer CT-F1250", 1979, 1981), ("Pioneer CT-93", 1991, 1995),
        ("Sony TC-KA7ES", 1992, 1997), ("Sony TC-K808ES", 1988, 1992),
        ("Aiwa AD-F990", 1982, 1986), ("Aiwa XK-S9000", 1991, 1995),
        ("Teac V-8030S", 1992, 1998), ("Denon DR-M44HX", 1985, 1990),
        ("Akai GX-95", 1988, 1991), ("Yamaha KX-1200", 1985, 1989),
        ("Marantz SD-60", 1986, 1990), ("Technics RS-B965", 1988, 1993),
        ("Revox B215", 1984, 1992), ("Tandberg TCD 3014", 1983, 1988),
        ("Sony TC-K777ES", 1985, 1989), ("Harman Kardon CD491", 1983, 1986),
        ("Akai GX-75", 1992, 1996), ("Onkyo TA-2570", 1989, 1993),
        ("Denon DR-M800", 1988, 1992), ("Pioneer CT-W806DR", 1997, 2002),
        ("Nakamichi BX-300", 1983, 1986), ("JVC TD-V1050", 1988, 1992),
        ("Luxman K-05", 1982, 1985), ("Sony TC-K909ES", 1995, 1999),
        ("Yamaha KX-930", 1991, 1996), ("Teac V-6030S", 1992, 1996),
        ("Tascam 122 mkIII", 1987, 1996), ("Onkyo TA-6711", 1990, 1994)
    ],
    "cd_player": [
        ("Sony CDP-101", 1982, 1985), ("Marantz CD-63SE", 1992, 1997), ("Denon DCD-1500", 1985, 1988),
        ("Pioneer PD-91", 1987, 1990), ("Technics SL-P1200", 1984, 1987),
        ("Philips CD-104", 1983, 1985), ("Onkyo DX-706", 1990, 1993), ("NAD 502", 1991, 1994),
        ("Yamaha CDX-1100", 1986, 1990), ("Cambridge CD4", 1986, 1989), ("Sony CDP-X707ES", 1991, 1995),
        ("Marantz CD-6000 OSE", 1999, 2002), ("Denon DCD-S10", 1996, 2000), ("Pioneer PD-S703", 1994, 1997),
        ("Technics SL-PS700", 1992, 1996), ("Philips CD-960", 1986, 1989), ("Onkyo C-7030", 2010, 2022),
        ("NAD C546BEE", 2011, 2024), ("Yamaha CD-S2100", 2014, 2024), ("Rega Apollo", 2005, 2024),
        ("Arcam CD37", 2008, 2013), ("Musical Fidelity A3.5 CD", 2004, 2008),
        ("Accuphase DP-75", 1993, 1997), ("Luxman D-03X", 2020, 2024),
        ("Cambridge CXC", 2015, 2024), ("Sony CDP-555ESD", 1987, 1990),
        ("Denon DCD-3560", 1993, 1997), ("Marantz SA-KI Ruby", 2018, 2024),
        ("Pioneer PD-T07A", 1992, 1996), ("Technics SL-G700", 2019, 2024)
    ],
    "tuner": [
        ("Kenwood KT-8300", 1975, 1979), ("Pioneer F-91", 1985, 1989),
        ("Sansui TU-9900", 1975, 1979), ("Marantz ST-7001", 2007, 2010),
        ("Denon TU-1500AE", 2004, 2008), ("Onkyo T-9090II", 1996, 2000),
        ("Technics ST-9030", 1977, 1981), ("Sony ST-J75", 1979, 1982),
        ("Luxman T-530", 1981, 1985), ("Rotel RT-1080", 2001, 2006),
        ("Revox B760", 1977, 1984), ("Accuphase T-1000", 2007, 2024),
        ("Yamaha T-85", 1985, 1989), ("Harman Kardon TU915", 1986, 1989),
        ("NAD 4155", 1984, 1987), ("Denon TU-580RD", 1995, 1999),
        ("Onkyo T-4555", 2005, 2009), ("Technics ST-S8", 1982, 1986),
        ("Kenwood KT-990D", 1984, 1988), ("Sansui TU-X701", 1987, 1991),
        ("Pioneer F-7000", 1978, 1982), ("Sony ST-S333ESG", 1991, 1995),
        ("Yamaha T-S500", 2012, 2024), ("Cambridge Azur 640T", 2005, 2010),
        ("Luxman T-117", 1984, 1989), ("Rotel RT-11", 2012, 2024),
        ("Accuphase T-1100", 2010, 2024), ("Denon TU-580", 1992, 1996),
        ("Onkyo T-9990", 1987, 1990), ("NAD C426", 2012, 2024)
    ],
    "speakers": [
        ("JBL L100", 1970, 1977), ("JBL L100 Classic", 2018, 2024),
        ("Bowers & Wilkins DM602", 1997, 2005), ("KEF 104/2", 1984, 1990),
        ("KEF LS50", 2012, 2024), ("Klipsch Heresy II", 1985, 1990),
        ("Klipsch Heresy IV", 2019, 2024), ("Tannoy Turnberry", 2004, 2024),
        ("Mission 770", 1978, 1985), ("Dynaudio Contour 1.3", 1992, 1998),
        ("Polk Monitor 10", 1978, 1984), ("Infinity Kappa 9", 1987, 1992),
        ("ELAC Debut B6", 2015, 2024), ("Wharfedale Linton", 1970, 1980),
        ("Wharfedale Linton Reissue", 2020, 2024), ("B&W 802 D3", 2015, 2024),
        ("Q Acoustics Concept 500", 2017, 2024), ("Canton Ergo 902", 2002, 2007),
        ("Acoustic Research AR-3a", 1967, 1973), ("Pioneer HPM-100", 1976, 1979),
        ("Rogers LS3/5A", 1975, 2024), ("Spendor SP100", 1994, 2024),
        ("Monitor Audio Silver 8", 2014, 2018), ("Focal Chorus 826V", 2007, 2014),
        ("DALI Oberon 5", 2018, 2024), ("Revel F208", 2013, 2024),
        ("Sonus Faber Olympica III", 2013, 2018), ("Magnepan MG1", 1976, 1983),
        ("Harbeth Super HL5", 2001, 2024), ("Audio Note AN-E", 1989, 2024)
    ],
    "equalizer": [
        ("Pioneer GR-777", 1987, 1992), ("Technics SH-8058", 1986, 1991),
        ("Sony SEQ-711", 1988, 1993), ("Onkyo EQ-35", 1984, 1987),
        ("Kenwood GE-7030", 1988, 1993), ("Yamaha EQ-630", 1984, 1988),
        ("Marantz EQ-551", 1987, 1991), ("Aiwa GE-880", 1986, 1989),
        ("Denon DE-70", 1987, 1992), ("JVC SEA-80", 1983, 1987),
        ("Pioneer SG-9500", 1977, 1980), ("Technics SH-GE90", 1990, 1994),
        ("Sony SEQ-310", 1984, 1987), ("Kenwood GE-1100", 1983, 1986),
        ("Yamaha EQ-550", 1983, 1987), ("Marantz EQ-10", 1984, 1988),
        ("Aiwa GE-980", 1988, 1991), ("Denon DE-2000", 1993, 1997),
        ("JVC SEA-M770", 1987, 1991), ("Sansui SE-9", 1982, 1985),
        ("Akai EQ-35", 1983, 1986), ("Technics SH-8065", 1984, 1988),
        ("Pioneer SG-9800", 1979, 1983), ("Sony SEQ-1001", 1987, 1990),
        ("Onkyo EQ-25", 1982, 1985), ("Luxman G-120A", 1981, 1984),
        ("NAD 1300", 1986, 1989), ("Denon DE-2500", 1995, 1998),
        ("Yamaha EQ-700", 1988, 1992), ("Rotel RE-2000", 1985, 1988)
    ]
}

# -------------------------------------------------------------------------
# Description generation helper
# -------------------------------------------------------------------------
def gpt_expand_text(title: str, category: str, year_from: int, year_to: int) -> str:
    """Ask OpenAI for a realistic 500-character catalog-style description."""
    prompt = f"""
    Write approximately 500 characters describing the {title}, a {category} manufactured between {year_from} and {year_to}.
    Include design, build, key specs, and sonic performance in factual tone (no marketing fluff).
    """
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.6,
    )
    return completion.choices[0].message.content.strip()

# -------------------------------------------------------------------------
# Main dataset builder
# -------------------------------------------------------------------------
def generate_dataset():
    products = []
    pid = 1
    for category, models in REAL_MODELS.items():
        for title, year_from, year_to in models:
            sku = f"{category[:2].upper()}-{pid:04d}"
            print(f"Generating: {title} ({category})...")
            description = gpt_expand_text(title, category, year_from, year_to)
            products.append({
                "id": pid,
                "sku": sku,
                "title": title,
                "description": description,
                "category": category,
                "manufactured_from": year_from,
                "manufactured_to": year_to
            })
            pid += 1
            time.sleep(1) # Don't overload API
    return products

# -------------------------------------------------------------------------
if __name__ == "__main__":
    data = generate_dataset()
    with open("data/products-sample.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Generated {len(data)} realistic products.")
