SCRIPTS := $(wildcard code/*.py)
OUTPUTS := $(SCRIPTS:.py=.out)

main.pdf: main.tex preamble.tex $(wildcard chapters/*.tex) $(OUTPUTS)
	tectonic main.tex

code/%.out: code/%.py
	python3 $< > $@

.PHONY: clean
clean:
	rm -f main.pdf code/*.out
