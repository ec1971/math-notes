SUBJECTS := $(patsubst %/main.tex,%,$(wildcard */main.tex))
OUTLINES := $(notdir $(basename $(wildcard outlines/*.tex)))
LATEXMK ?= latexmk

.PHONY: all clean pdfs publish-pdfs outlines ai-session-01 $(SUBJECTS)
all: $(SUBJECTS) outlines

# Regular files for GitHub's PDF viewer; pdfs/ remains local symlinks.
publish-pdfs: all
	@mkdir -p published
	@for subject in $(SUBJECTS); do cp "$$subject/build/main.pdf" "published/$$subject.pdf" || exit $$?; done
	@for outline in $(OUTLINES); do cp "outlines/build/$$outline.pdf" "published/$$outline-outline.pdf" || exit $$?; done

$(SUBJECTS):
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "Install a TeX distribution providing latexmk and pdflatex (see README.md)."; exit 1; }
	cd $@ && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=build main.tex
	@mkdir -p pdfs
	@ln -sfn ../$@/build/main.pdf pdfs/$@.pdf

outlines:
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "Install a TeX distribution providing latexmk and pdflatex (see README.md)."; exit 1; }
	@mkdir -p pdfs
	@for outline in $(OUTLINES); do \
		$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 -outdir=outlines/build "outlines/$$outline.tex" || exit $$?; \
		ln -sfn "../outlines/build/$$outline.pdf" "pdfs/$$outline-outline.pdf" || exit $$?; \
	done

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
	@for outline in $(OUTLINES); do \
		if [ -f "outlines/build/$$outline.pdf" ]; then \
			ln -sfn "../outlines/build/$$outline.pdf" "pdfs/$$outline-outline.pdf" || exit $$?; \
		fi; \
	done

clean:
	@command -v $(LATEXMK) >/dev/null 2>&1 || { echo "latexmk is required for cleanup."; exit 1; }
	@for subject in $(SUBJECTS); do (cd "$$subject" && $(LATEXMK) -c -outdir=build main.tex) || exit $$?; done
	@for outline in $(OUTLINES); do $(LATEXMK) -c -outdir=outlines/build "outlines/$$outline.tex" || exit $$?; done
