.DEFAULT_GOAL := help

UV ?= uv
HOST ?= 127.0.0.1
PORT ?= 8001
LANG ?= zh
ALL_VERSIONS ?= 0
SITE_DIR ?= site
BUILD_DIR ?= .build
PYTHON ?= python3
OXIPNG ?= oxipng
PNG_MIN_BYTES ?= 1000000

.PHONY: help install serve serve-all build check-pairing images-check images-fix clean

help: ## Show available commands
	@awk 'BEGIN { FS = ":.*## "; printf "Usage: make <target>\n\n" } \
	/^[a-zA-Z0-9_-]+:.*## / { printf "  %-14s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install the locked dependencies with uv
	$(UV) sync --locked

serve: ## Start live preview for one locale (LANG=zh|en, HOST, PORT)
	$(UV) run --locked python scripts/build-site.py serve --lang "$(LANG)" --host "$(HOST)" --port "$(PORT)"

serve-all: ## Build and serve the full multi-language/versioned site locally
	$(UV) run --locked python scripts/build-site.py serve-all --host "$(HOST)" --port "$(PORT)"

check-pairing: ## Verify zh/en page, anchor, and navigation parity
	$(UV) run --locked python scripts/build-site.py check-pairing

build: ## Build bilingual versioned site (set ALL_VERSIONS=1 to include archived refs)
	$(UV) run --locked python scripts/build-site.py build $(if $(filter 1 true,$(ALL_VERSIONS)),--all-versions,)

images-check: ## Check large PNGs for lossless savings without changing files
	$(PYTHON) scripts/optimize-screenshots.py check --oxipng "$(OXIPNG)" --min-bytes "$(PNG_MIN_BYTES)"

images-fix: ## Losslessly optimize large PNGs in place
	$(PYTHON) scripts/optimize-screenshots.py fix --oxipng "$(OXIPNG)" --min-bytes "$(PNG_MIN_BYTES)"

clean: ## Remove generated site and staging directories
	rm -rf $(SITE_DIR) $(BUILD_DIR)
