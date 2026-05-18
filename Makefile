.PHONY: setup build run test clean

setup:
	cd orchestrator && python3 -m venv venv && ./venv/bin/pip install -r requirements.txt
	cd core && go mod tidy

build:
	cd core && go build -o rat-trap-server main.go

run:
	cd orchestrator && ../core/rat-trap-server & ./venv/bin/python3 main.py

test:
	python3 mock_scanner.py

clean:
	rm -rf core/rat-trap-server logs/*.log orchestrator/data/*.json
