build: ## Build the Docker image
	docker build -t monitoreo-e2e-test .

run: ## Run the Docker container
	docker run --env-file .env monitoreo-e2e-test

test: ## Run the tests
	docker run --env-file .env monitoreo-e2e-test pytest

shell: ## Open a shell in the Docker container
	docker run -it --env-file .env monitoreo-e2e-test /bin/bash

.DEFAULT_GOAL := help
help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: build run test help shell