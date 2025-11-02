
PY=python
PDF=tex/build/main.pdf

all: setup constants validate appendices pdf

setup:
	$(PY) -m pip install -q -r code/env/requirements.txt

constants:
	$(PY) code/constants/export_constants.py

validate:
	$(PY) code/validation/sanity_check.py

appendices:
	$(PY) code/latex/build_appendix_audit.py
	$(PY) code/latex/build_appendix_experiments.py

pdf:
	cd tex && \
	if command -v latexmk >/dev/null 2>&1; then \
		latexmk -pdf -interaction=nonstopmode -shell-escape main.tex; \
	elif command -v pdflatex >/dev/null 2>&1; then \
		pdflatex -interaction=nonstopmode main.tex || true; \
		if command -v biber >/dev/null 2>&1; then biber main || true; fi; \
		pdflatex -interaction=nonstopmode main.tex || true; \
		pdflatex -interaction=nonstopmode main.tex || true; \
	else \
		echo "pdflatex não encontrado; pulando compilação do PDF."; \
	fi
	@echo "[OK] Alvo pdf finalizado (se disponível)."

clean:
	cd tex && rm -f *.aux *.bbl *.bcf *.blg *.log *.out *.run.xml *.toc *.synctex.gz *.lot *.lof
	rm -f $(PDF)
	rm -f out/*.json out/*.csv tex/appendix-*.tex

.PHONY: all setup constants validate appendices pdf clean
