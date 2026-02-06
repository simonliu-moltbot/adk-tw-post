IMAGE_NAME := adk-tw-post

.PHONY: build run dev clean

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -p 8000:8000 --env-file .env $(IMAGE_NAME)

dev:
	# Assumes local environment has dependencies installed
	adk web . --reload-agents

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
