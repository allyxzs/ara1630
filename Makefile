.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1630 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1630 demo
grafico:
	./bin/ara1630 grafico assets/grafico.svg
serve:
	./bin/ara1630 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1630 grafico /tmp/ara1630-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1630-grafico-check.svg
	./bin/ara1630 demo > /dev/null
	./bin/ara1630 samples exemplo/exemplo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
