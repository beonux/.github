.PHONY: build check preview

build:
	@python3 tools/build.py

check: build
	@python3 scripts/check-readme.py
	@test -f profile/README.md
	@test -f assets/hero-dark.svg
	@test -f assets/hero-light.svg
	@echo "[check] beonux .github profile checks passed."

preview: build
	@xdg-open preview.html >/dev/null 2>&1 &
