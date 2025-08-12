.PHONY: venv run clean

VENV_DIR = .venv
PYTHON = $(VENV_DIR)/bin/python3
PIP = $(VENV_DIR)/bin/pip

venv:
	@echo "Setting up virtual environment..."
	@if [ ! -d "$(VENV_DIR)" ]; then \
		python3 -m venv $(VENV_DIR); \
		echo "Virtual environment created."; \
	else \
		echo "Virtual environment already exists."; \
	fi
	@echo "Installing dependencies..."
	@$(PIP) install -r requirements.txt
	@echo "Dependencies installed."

run: venv
	@echo "Running KapiRPG..."
	@$(PYTHON) main.py

clean:
	@echo "Cleaning up virtual environment..."
	@rm -rf $(VENV_DIR)
	@echo "Virtual environment removed."
