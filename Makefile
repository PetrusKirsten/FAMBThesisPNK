.PHONY: all pdf clean distclean check

all: pdf

pdf:
	latexmk -pdf main.tex

clean:
	latexmk -c main.tex

distclean:
	latexmk -C main.tex

check:
	python scripts/check_project.py

