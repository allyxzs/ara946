.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara946 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara946 demo

grafico:
	./bin/ara946 grafico assets/grafico.svg

serve:
	./bin/ara946 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara946 grafico /tmp/ara946-grafico-check.svg
	diff assets/grafico.svg /tmp/ara946-grafico-check.svg
	./bin/ara946 demo > /dev/null
	./bin/ara946 analisar exemplo/marca.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
