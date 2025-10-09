# ============================================
# 🧠 Makefile — FactCheckerAI
# Setup, run and environment management
# ============================================

VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

# ========================
# Setup
# ========================

venv:
	@echo "🔧 Creating virtual environment..."
	python3 -m venv $(VENV)
	@echo "✅ Virtual environment created in $(VENV)"

install: venv
	@echo "📦 Installing dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "✅ Dependencies installed."

# ========================
# Execution
# ========================

run:
ifndef URL
	$(error ❌ Please provide a video URL: make run URL="https://...")
endif
	@echo "🚀 Running FactCheckerAI pipeline..."
	$(PYTHON) -m factcheckerai.cli -i "$(URL)"

# ========================
# Cleanup
# ========================

clean:
	@echo "🧹 Cleaning up..."
	rm -rf __pycache__ */__pycache__ .pytest_cache .mypy_cache tmp .venv
	find . -type f -name '*.pyc' -delete
	@echo "✅ Cleaned."

# ========================
# Help
# ========================

help:
	@echo ""
	@echo "🧠 FactCheckerAI - Available commands:"
	@echo ""
	@echo "  make venv        → Create a virtual environment"
	@echo "  make install     → Install dependencies from requirements.txt"
	@echo "  make run URL=... → Run the pipeline for a specific video URL"
	@echo "  make clean       → Remove caches and virtual environment"
	@echo "  make help        → Show this help message"
	@echo ""
