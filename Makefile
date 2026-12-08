.DEFAULT_GOAL := help

UV ?= uv
ZENSICAL ?= $(UV) run --locked zensical
HOST ?= 127.0.0.1
PORT ?= 8001
SITE_DIR ?= site
PYTHON ?= python3
OXIPNG ?= oxipng
PNG_MIN_BYTES ?= 1000000

.PHONY: help install serve build images-check images-fix clean

help: ## Show available commands
	@awk 'BEGIN { FS = ":.*## "; printf "Usage: make <target>\n\n" } \
	/^[a-zA-Z0-9_-]+:.*## / { printf "  %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install the locked dependencies with uv
	$(UV) sync --locked

serve: ## Start live preview (set HOST or PORT to override)
	$(ZENSICAL) serve --dev-addr $(HOST):$(PORT)

build: ## Build the site with strict checks
	$(ZENSICAL) build --strict

images-check: ## Check large PNGs for lossless savings without changing files
	$(PYTHON) scripts/optimize-screenshots.py check --oxipng "$(OXIPNG)" --min-bytes "$(PNG_MIN_BYTES)"

images-fix: ## Losslessly optimize large PNGs in place
	$(PYTHON) scripts/optimize-screenshots.py fix --oxipng "$(OXIPNG)" --min-bytes "$(PNG_MIN_BYTES)"

clean: ## Remove generated site files
	rm -rf $(SITE_DIR)
