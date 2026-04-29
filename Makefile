.PHONY: all install run debug lint lint-strict

MAIN=a_maze_ing.py


all: install run


install:
	python3 -m pip install --upgrade pip
	python3 -m pip install -r dependencies/requirements.txt

run:
	python3 $(MAIN) config.txt

debug:
	python3 -m pdb $(MAIN) config.txt

clean:
	@find -type d -iname "__pycache__" | xargs rm -rf
	@find -type d -iname ".mypy_cache" | xargs rm -rf
	@find -type f -iname "*.pyc" | xargs rm -rf

lint:
	python3 -m flake8 . --exclude=venv
	python3 -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude 'venv'

lint-strict:
	python3 -m flake8 . --exclude=venv
	python3 -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude 'venv' --strict