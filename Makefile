MACROS_DIR=Macros

macros-build-all: ## Discover all macros and create relative symlinks in All/ folder
	python3 scripts/macros/build_all.py
