
import json
from pathlib import Path
from datetime import datetime, timezone

const_path = Path("out/constants_report.json")
out_tex = Path("tex/appendix-audit.tex")

if not const_path.exists():
    print("[WARN] constants_report.json não encontrado; gerando placeholder")
    data = {"version":"N/A","timestamp":datetime.now(timezone.utc).isoformat(),"parameters":{}}
else:
    data = json.loads(const_path.read_text(encoding="utf-8"))

lines = []
lines.append("% Gerado automaticamente")
lines.append("\\section*{Auditoria: constantes e parâmetros}")
lines.append("\\noindent Esta seção sumariza as constantes efetivas e parâmetros usados nos argumentos teóricos.")
lines.append("\\begin{itemize}")
lines.append(f"\\item Versão do relatório: {data.get('version','N/A')}")
lines.append(f"\\item Timestamp (UTC): {data.get('timestamp','N/A')}")
src = data.get("sources", {})
if src:
    lines.append("\\item Fontes:")
    lines.append("\\begin{itemize}")
    for k,v in src.items():
        lines.append(f"\\item {k}: {v}")
    lines.append("\\end{itemize}")
params = data.get("parameters", {})
if params:
    lines.append("\\item Parâmetros adotados:")
    lines.append("\\begin{itemize}")
    for k,v in params.items():
        lines.append(f"\\item {k}: {v}")
    lines.append("\\end{itemize}")
lines.append("\\end{itemize}")

out_tex.write_text("\n".join(lines)+"\n", encoding="utf-8")
print(f"[OK] {out_tex} gerado")
