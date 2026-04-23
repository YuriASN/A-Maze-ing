.Phony: all install run debug lint lint-strict

MAIN=a_maze_ing.py


all: install run


install:
	python3 -m pip install --upgrade pip
	python3 -m pip install -r dependencies/requirements.txt

run:
	python $(MAIN) config.txt

debug:
	python -m pdb $(MAIN) config.txt

clean:
	@find -type d -iname "__pycache__" | xargs rm -rf
	@find -type d -iname *.pyc | xargs rm -rf
	@find -type d -iname ".mypy_cache" | xargs rm -rf

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict