PYTHON := venv/bin/python3
PIP := venv/bin/pip

.PHONY: install run test clean

venv/bin/python3:
	python3 -m venv venv

install: venv/bin/python3
	$(PIP) install -r requirements.txt

run: install
	$(PYTHON) server.py

test: install
	$(PYTHON) -m pytest -v ./test_controllers.py

clean:
	rm -rf venv .pytest_cache __pycache__