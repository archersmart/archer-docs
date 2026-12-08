.DEFAULT_GOAL := help

UV ?= uv
MKDOCS ?= $(UV) run --locked mkdocs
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
	$(MKDOCS) serve --dev-addr $(HOST):$(PORT)

build: ## Build the site with strict checks
	$(MKDOCS) build --strict

clean: ## Remove generated site files
	rm -rf $(SITE_DIR)
