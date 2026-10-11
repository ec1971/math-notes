SUBJECTS := $(patsubst %/main.tex,%,$(wildcard */main.tex))
LATEXMK ?= latexmk

.PHONY: all clean $(SUBJECTS)
all: $(SUBJECTS)

$(SUBJECTS):
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "Install a TeX distribution providing latexmk and pdflatex (see README.md)."; exit 1; }
	cd $@ && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=build main.tex

clean:
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "latexmk is required for cleanup."; exit 1; }
	@for subject in $(SUBJECTS); do (cd "$$subject" && $(LATEXMK) -c -outdir=build main.tex) || exit $$?; done
