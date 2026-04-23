# MAIN=a_maze_ing.py config.txt
MAIN=a_maze_ing.py

install:
	# pip install -r requirements.txt

run:
	python $(MAIN) config.txt

debug:
	python -m pdb $(MAIN) config.txt

clean:
	rm -rf __pycache__ .mypy_cache *.pyc

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict