# ============================================
# Makefile — FactCheckerAI
# Setup, CLI pipeline, and Web interface
# ============================================

VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

# ========================
# Setup
# ========================

venv:
	@echo "Creating virtual environment..."
	python3 -m venv $(VENV)
	@echo "Virtual environment created in $(VENV)"

install: venv
	@echo "Installing dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "Dependencies installed."

# ========================
# Execution
# ========================

run-cli:
ifndef URL
	$(error Please provide a video URL: make run-cli URL="https://...")
endif
	@echo "Running FactCheckerAI CLI pipeline..."
	$(PYTHON) -m factcheckerai.cli -i "$(URL)"

run-web:
	@echo "Starting FactCheckerAI web interface..."
	$(PYTHON) -m uvicorn factcheckerai.web.server:app --reload

# ========================
# Cleanup
# ========================

clean:
	@echo "Cleaning up..."
	rm -rf __pycache__ */__pycache__ .pytest_cache .mypy_cache tmp downloads
	find . -type f -name '*.pyc' -delete
	@echo "Cleaned."

# ========================
# Help
# ========================

help:
	@echo ""
	@echo "FactCheckerAI - Available commands:"
	@echo ""
	@echo "  make venv           → Create a virtual environment"
	@echo "  make install        → Install dependencies from requirements.txt"
	@echo "  make run-cli URL=.. → Run the CLI pipeline for a specific video"
	@echo "  make run-web        → Start FastAPI web interface (localhost:8000)"
	@echo "  make clean          → Remove caches, tmp and virtual environment"
	@echo "  make help           → Show this help message"
	@echo ""
