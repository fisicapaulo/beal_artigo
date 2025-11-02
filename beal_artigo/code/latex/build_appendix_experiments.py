
import json, csv
from pathlib import Path

val_path = Path("out/validation_report.json")
out_tex = Path("tex/appendix-experimentos.tex")

summary = {}
if val_path.exists():
    summary = json.loads(val_path.read_text(encoding="utf-8")).get("summary", {})

lines = []
lines.append("% Gerado automaticamente")
lines.append("\\section*{Experimentos: estatísticas e piores casos}")
if not summary:
    lines.append("Relatório não encontrado. Execute \\texttt{make validate}.")
else:
    def block(title, key):
        s = summary.get(key, {})
        if not s or "count" not in s: return
        lines.append(f"\\subsection*{{{title}}}")
        lines.append("\\begin{itemize}")
        for k in ["count","min","p01","p05","p10","median","p90","mean"]:
            if k in s:
                lines.append(f"\\item {k}: {s[k]}")
        lines.append("\\end{itemize}")
    block("Global (delta)", "global")
    block("Quase-balanceado (delta)", "balanced")
    block("Desbalanceado em a (delta)", "unbalanced_a")
    block("Desbalanceado em b (delta)", "unbalanced_b")

    worst = summary.get("worst", {})
    if worst:
        lines.append("\\subsection*{Exemplo de pior caso (global)}")
        g = worst.get("global")
        if g:
            lines.append("\\begin{verbatim}")
            lines.append(str(g))
            lines.append("\\end{verbatim}")

out_tex.write_text("\n".join(lines)+"\n", encoding="utf-8")
print(f"[OK] {out_tex} gerado")
