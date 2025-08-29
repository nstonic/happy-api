
lint: ## Проверяет линтерами код в репозитории
	uvx ruff check ./happy_api
	uvx --with pydantic --python 3.12 mypy ./happy_api

format:  ## Запуск автоформатера
	uvx ruff check --fix ./happy_api
