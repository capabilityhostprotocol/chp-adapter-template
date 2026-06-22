.PHONY: install test conformance build publish clean

install:        ## Install in editable mode with dev extras
	pip install -e ".[dev]"

test:           ## Run the test suite (conformance + behavior)
	python -m pytest -q

conformance:    ## Run only the conformance checks
	python -m pytest -q -k conformant

build:          ## Build wheel + sdist into dist/
	python -m build

publish: build  ## Upload to PyPI (requires credentials / trusted publisher)
	python -m twine upload dist/*

clean:
	rm -rf dist build *.egg-info .pytest_cache
