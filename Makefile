.DEFAULT_GOAL := help

UV ?= uv
HOST ?= 127.0.0.1
PORT ?= 8001
# LANG is normally a system locale (e.g. C.UTF-8). Keep make serve LANG=en working.
ifeq ($(origin LANG),command line)
DOCS_LANG ?= $(LANG)
else
DOCS_LANG ?= $(or $(filter zh en,$(LANG)),zh)
endif
ALL_VERSIONS ?= 0
PNG_MIN_BYTES ?= 30000
FILES ?=
BASE ?=

PYTHON := $(UV) run --locked python
SITE := $(PYTHON) scripts/build-site.py
ADDRESS = --host "$(HOST)" --port "$(PORT)"
IMAGES := $(PYTHON) scripts/optimize-screenshots.py
IMAGE_ARGS = --min-bytes "$(PNG_MIN_BYTES)" $(if $(BASE),--changed-since "$(BASE)") $(FILES)

.PHONY: help install serve serve-all preview check check-pairing build images-check images-fix clean

help: ## Show commands and common options
	@awk 'BEGIN { FS = ":.*## "; print "Usage: make <target> [NAME=value]" } \
	/^##@ / { printf "\n%s\n", substr($$0, 5) } \
	/^[a-zA-Z0-9_-]+:.*## / { printf "  %-15s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)
	@printf '\nPreview: http://%s:%s/  (override HOST and PORT)\n' "$(HOST)" "$(PORT)"

##@ Local preview

install: ## Install locked dependencies and register Git hooks if lefthook is available
	$(UV) sync --locked
	@if command -v lefthook >/dev/null 2>&1; then lefthook install; fi

serve: ## Live preview in Chinese (DOCS_LANG=en for English)
	$(SITE) serve --lang "$(DOCS_LANG)" $(ADDRESS)

serve-all: build ## Build and serve the bilingual site with version and language switching
preview: ## Serve the existing site/ without rebuilding
serve-all preview:
	$(SITE) serve-all --no-build $(ADDRESS)

##@ Validation and build

check: override BASE := $(or $(BASE),HEAD)
check: images-check build ## Check local PNG changes and build both languages (BASE=upstream/main for a branch)

check-pairing: ## Check page, anchor and navigation parity without building
	$(SITE) check-pairing

build: ## Build both languages and verify images (ALL_VERSIONS=1 includes archived refs)
	$(SITE) build $(if $(filter 1 true,$(ALL_VERSIONS)),--all-versions)

clean: ## Remove only generated site/ and .build/ directories
	rm -rf -- site .build

##@ Screenshots (all PNGs over 30 KB by default, narrow with BASE=HEAD or FILES=...)

images-check: ## Report compression opportunities without modifying files
	$(IMAGES) check $(IMAGE_ARGS)

images-fix: ## Optimize selected screenshots in place
	$(IMAGES) fix $(IMAGE_ARGS)
