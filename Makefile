STACK = docker compose
.PHONY: up seed test validate-course e2e
up:
	$(STACK) up --build -d
seed:
	$(STACK) run --rm seed
test:
	$(STACK) run --rm -e PYLAB_LIVE_RUNNER=1 validator python -m pytest -q tests
	$(STACK) run --rm -e PYLAB_LIVE_SANDBOX=1 runner python -m unittest discover -s tests -v
	docker build --target test frontend
validate-course:
ifdef PYTHON
	$(PYTHON) scripts/validate_course.py
else
	$(STACK) run --rm validator
endif
e2e:
	cd frontend && npm install && npx playwright test
