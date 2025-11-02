# Monorepo: Artigo + Cálculo de Constantes + Validação + Apêndices

Fluxo:
- make setup: instala dependências Python
- make constants: gera out/constants_report.json
- make validate: gera out/validation_report.json e out/samples.csv
- make appendices: gera tex/appendix-audit.tex e tex/appendix-experimentos.tex
- make pdf: compila o PDF em tex/build/main.pdf (se latex estiver disponível)
- make all: roda tudo na ordem
