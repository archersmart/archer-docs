.DEFAULT_GOAL := help

UV ?= uv
ZENSICAL ?= $(UV) run --locked zensical
HOST ?= 127.0.0.1
PORT ?= 8001
SITE_DIR ?= site

.PHONY: help install serve build clean

help: ## Show available commands
	@awk 'BEGIN { FS = ":.*## "; printf "Usage: make <target>\n\n" } \
	/^[a-zA-Z0-9_-]+:.*## / { printf "  %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install the locked dependencies with uv
	$(UV) sync --locked

serve: ## Start live preview (set HOST or PORT to override)
	$(ZENSICAL) serve --dev-addr $(HOST):$(PORT)

build: ## Build the site with strict checks
	$(ZENSICAL) build --strict

clean: ## Remove generated site files
	rm -rf $(SITE_DIR)
