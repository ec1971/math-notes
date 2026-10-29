SUBJECTS := $(patsubst %/main.tex,%,$(wildcard */main.tex))
LATEXMK ?= latexmk

.PHONY: all clean pdfs ai-session-01 $(SUBJECTS)
all: $(SUBJECTS)

$(SUBJECTS):
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "Install a TeX distribution providing latexmk and pdflatex (see README.md)."; exit 1; }
	cd $@ && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=build main.tex
	@mkdir -p pdfs
	@ln -sfn ../$@/build/main.pdf pdfs/$@.pdf

# A printable session worksheet, separate from the permanent AI reference.
ai-session-01:
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "Install a TeX distribution providing latexmk and pdflatex (see README.md)."; exit 1; }
	cd ai/projects/calibration && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=build session-01.tex

pdfs:
	@mkdir -p pdfs
	@for subject in $(SUBJECTS); do \
		if [ -f "$$subject/build/main.pdf" ]; then \
			ln -sfn "../$$subject/build/main.pdf" "pdfs/$$subject.pdf" || exit $$?; \
		fi; \
	done

clean:
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "latexmk is required for cleanup."; exit 1; }
	@for subject in $(SUBJECTS); do (cd "$$subject" && $(LATEXMK) -c -outdir=build main.tex) || exit $$?; done
