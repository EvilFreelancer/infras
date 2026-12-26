PYTHON ?= python3
SKILLS := .agents/skills
INDEX := $(SKILLS)/server-discovery/scripts/render_index.py

.PHONY: check render test
check:
	$(PYTHON) -B -m unittest discover -s tests
	$(PYTHON) -B $(INDEX) --check

render:
	$(PYTHON) -B -m unittest discover -s tests -k Inventory
	$(PYTHON) -B $(INDEX)

test: check
	$(PYTHON) -B -m unittest discover -s $(SKILLS)/server-discovery/tests
	$(PYTHON) -B -m unittest discover -s $(SKILLS)/gpu-server-setup/tests
	$(PYTHON) -B -m unittest discover -s $(SKILLS)/server-healthcheck/tests
