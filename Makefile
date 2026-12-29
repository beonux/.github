.PHONY: build check preview

build:
	@python3 tools/build.py

check: build
	@python3 scripts/check-diagrams.py
	@python3 scripts/check-readme.py
	@python3 scripts/check_names.py
	@test -f profile/README.md
	@test -f assets/hero-dark.svg
	@test -f assets/hero-light.svg
	@echo "[check] beonux .github profile checks passed."

preview: build
	@xdg-open preview.html >/dev/null 2>&1 &

.PHONY: bench
bench:
	@bash scripts/bench.sh

.PHONY: coverage
coverage:
	@bash scripts/coverage.sh

.PHONY: test
test: check
	@python3 -m unittest discover -s tests -v

.PHONY: lean
lean:
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

.PHONY: telemetry
telemetry:
	@python3 scripts/observability.py

.PHONY: sbom
sbom:
	@python3 scripts/sbom.py --verify

.PHONY: verify-org
verify-org:
	@bash scripts/verify-all-repos.sh --skip-fetch
