# The slides of backpropagate.ai sessions. See README.md.
#
#   make            figures, then each deck as HTML (open session-01.html; press P for the presenter view)
#   make pdf        each deck as PDF, with the notes, into out/
#   make shots      one PNG per slide into out/shots/, to look through a deck quickly
#   make check      flag every slide that runs past the margins or sits off the twelve-column grid
#   make gridshots  the same, with a PNG of each slide and the columns drawn over it, into out/grid/
#   make scripts    each talk slide by slide, from its deck, into out/
#   make art        copy the site's pictures from ../assets into art/
#   make serve      a local server that rebuilds on save: http://localhost:8080
#   make clean      remove what the build made

DECKS   := session-01
MARP    := ./node_modules/.bin/marp --config marp.config.mjs --no-stdin
PY      ?= $(firstword $(wildcard /opt/anaconda3/bin/python3) python3)
TEXBIN  := $(firstword $(wildcard /usr/local/texlive/*/bin/universal-darwin))
TEX     := $(if $(TEXBIN),$(TEXBIN)/xelatex,xelatex)
PDF2SVG := $(firstword $(wildcard /opt/homebrew/bin/pdftocairo) pdftocairo)
export PATH := /opt/homebrew/bin:$(TEXBIN):$(PATH)

# Marp needs a Chromium for PDF and PNG. Playwright's headless shell starts fastest; Chrome also works.
BROWSER ?= $(firstword $(wildcard $(HOME)/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-arm64/chrome-headless-shell))
ifneq ($(BROWSER),)
CHROME  := --browser chrome --browser-path "$(BROWSER)" --browser-timeout 120
endif

TEXFIGS := $(patsubst figures/tex/%.tex,figures/%.svg,$(filter-out figures/tex/preamble.tex,$(wildcard figures/tex/*.tex)))
SRCFIGS := $(patsubst figures/src/%.svg,figures/%.svg,$(wildcard figures/src/*.svg))
FIGS    := $(TEXFIGS) $(SRCFIGS)
PCT     := %
# Each deck needs only its own figures: figures/lecture-*.svg for lecture.md, and so on.
DECKFIGS = $(filter figures/$(1)-$(PCT),$(FIGS))

.PHONY: all pdf shots check gridshots scripts art serve figures clean
all: figures $(DECKS:%=%.html)
pdf: figures $(DECKS:%=out/%.pdf)
figures: $(foreach d,$(DECKS),$(call DECKFIGS,$(d)))

# A figure drawn in LaTeX (TikZ): xelatex with the site's fonts, then the PDF page becomes SVG.
figures/%.svg: figures/tex/%.tex figures/tex/preamble.tex
	@mkdir -p figures/tex/build
	cd figures/tex && $(TEX) -interaction=nonstopmode -halt-on-error -output-directory=build $*.tex > /dev/null || (tail -25 build/$*.log; false)
	$(PDF2SVG) -svg figures/tex/build/$*.pdf $@

# A figure drawn as SVG with live text: its glyphs become outlines, so it looks the same anywhere.
figures/%.svg: figures/src/%.svg tools/outline.py
	$(PY) tools/outline.py $< $@

.SECONDEXPANSION:
%.html: %.md theme/backpropagate.css marp.config.mjs $$(call DECKFIGS,$$*)
	$(MARP) $< -o $@

out/%.pdf: %.md theme/backpropagate.css marp.config.mjs $$(call DECKFIGS,$$*)
	$(MARP) $(CHROME) --pdf --pdf-notes --pdf-outlines $< -o $@

shots:
	@for d in $(DECKS); do rm -rf out/shots/$$d; mkdir -p out/shots/$$d; $(MARP) $(CHROME) --images png --image-scale 0.5 $$d.md -o out/shots/$$d/slide.png > /dev/null; done
	@echo "out/shots/"

check:
	@status=0; for d in $(DECKS); do echo "== $$d"; $(MARP) --template bare $$d.md -o .check.html > /dev/null && $(PY) tools/check.py .check.html || status=1; done; rm -f .check.html; exit $$status

gridshots:
	@for d in $(DECKS); do echo "== $$d"; rm -rf out/grid/$$d; $(MARP) --template bare $$d.md -o .check.html > /dev/null && $(PY) tools/check.py .check.html --overlay out/grid/$$d; $(PY) tools/sheets.py out/grid/$$d > /dev/null; done; rm -f .check.html; echo "out/grid/"

scripts:
	@mkdir -p out; for d in $(DECKS); do $(PY) tools/script.py $$d.md out/$$d-script.md; done

art:
	cp ../assets/art/*.svg art/; cp ../assets/logo/logo-wordmark.svg ../assets/logo/logo-mark.svg art/

serve:
	$(MARP) --server .

clean:
	rm -rf out/* figures/tex/build $(FIGS) $(DECKS:%=%.html)
