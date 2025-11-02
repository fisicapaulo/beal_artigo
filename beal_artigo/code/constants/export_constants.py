
import json, math, time
from pathlib import Path
from datetime import datetime, timezone

OUT = Path("out")
OUT.mkdir(exist_ok=True, parents=True)

constants = {
    "version": "0.1",
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "sources": {
        "archimedean": "Matveev 2000 / Baker–Wüstholz",
        "padic": "Yu 1999",
        "S_units": "Evertse–Győry–Stewart–Tijdeman 1988; ESS 2002"
    },
    "parameters": {
        "t_linear_forms": 3,
        "degree_D": 1,
        "archimedean_bound_C": 1.0e6,
        "padic_bound_Cp": 1.0e5,
        "S_units_c0": 50.0,
        "S_units_CS": 10.0
    },
    "notes": "Valores são placeholders conservadores; substitua por deduções auditáveis."
}

Path("out/constants_report.json").write_text(json.dumps(constants, indent=2), encoding="utf-8")
print("[OK] out/constants_report.json gerado")
