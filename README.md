# API Tools

Библиотека предоставляет набор инструментов для создания API-wrapper библиотек.

<!-- TOC -->

* [API Tools](#api-tools)
    * [Ключевые возможности библиотеки](#ключевые-возможности-библиотеки)
    * [Пример использования](#пример-использования)
        * [Пример готовой обертки для endpoint:](#пример-готовой-обертки-для-endpoint)
        * [Исключения](#исключения)
        * [Клиент](#клиент)
    * [Как развернуть local-окружение](#как-развернуть-local-окружение)
    * [Как установить python-пакет](#как-установить-python-пакет)
        * [Как запустить линтеры Python](#как-запустить-линтеры-python)
        * [Как запустить тесты](#как-запустить-тесты)
    * [Поддерживаемые версии Python и зависимостей](#поддерживаемые-версии-python-и-зависимостей)
    * [Документация](#документация)
    * [Разработчикам библиотеки](#разработчикам-библиотеки)

<!-- TOC --></a>

## Ключевые возможности библиотеки

Ключевые возможности библиотеки:

- Полностью декларативный стиль отправки запроса
- Строгая валидация данных перед отправкой запросов
- Все поля модели полностью поддерживают интерфейс полей `pydantic`
- Базовый класс клиента, работающие через `contextvars`
- Возможность отправить запрос из любого места в коде благодаря `contextvars`

## Пример использования

### Отправка простого запроса с JSON payload:

```py
from happy_api import BaseRequest


class MyRequest(BaseRequest):
    items: list[str]

    _url = 'https://items/endpoint'
    _method = 'POST'


request = MyRequest(items=['item1', 'item2'])
response = request.send()
```

Запрос будет отправлен методом `POST` на endpoint 'https://items/endpoint' c payload в формате JSON `["item1", "item2"]`
Класс `BaseRequest` предоставляет синхронный и асинхронный способы отправки запроса:

```py
request = MyRequest(items=['item1', 'item2'])
response = request.send()
response = await request.asend()
```

### Добавление Headers и других типов параметров

Добавляем api_key в заголовки запроса.

```py
import os
from happy_api import BaseRequest, HeaderField


class MyRequest(BaseRequest):
    api_key: HeaderField[str] = os.environ["API_KEY"]
    items: list[str]

    _url = 'https://items/endpoint'
    _method = 'POST'


request = MyRequest(items=['item1', 'item2'])
response = request.send()
```

Помимо HeaderField есть так же типы:

- QueryField - добавляет Query параметр в запрос
- PathField - добавляет параметр в path

```py
import os
from happy_api import BaseRequest, HeaderField, QueryField, PathField


class MyRequest(BaseRequest):
    api_key: HeaderField[str] = os.environ["API_KEY"]
    item_id: PathField[int]
    item_param: QueryField[str]

    _url = 'https://items/{item_id}/endpoint'
    _method = 'GET'


request = MyRequest(item_id=1, item_param='foo')
response = request.send()
```

Параметр `item_param` будет подставлен в url. Итоговый GET-запрос будет отправлен на url
`https://items/1/endpoint?item_param=foo`.

### Методы класса BaseRequest

- `check_response` - проверка response после получения

```py
import os
import httpx
from happy_api import BaseRequest, HeaderField, QueryField, PathField


class MyRequest(BaseRequest):
    api_key: HeaderField[str] = os.environ["API_KEY"]
    item_id: PathField[int]
    item_param: QueryField[str]

    _url = 'https://items/{item_id}/endpoint'
    _method = 'GET'

    def check_response(self, response: httpx.Response) -> None:
        response.raise_for_status()


request = MyRequest(item_id=1, item_param='foo')
response = request.send()
```

- `get_url` - в случае если, требуется логика для получения url

```py
import os
from happy_api import BaseRequest, HeaderField, QueryField, PathField


class MyRequest(BaseRequest):
    api_key: HeaderField[str] = os.environ["API_KEY"]
    item_id: PathField[int]
    item_param: QueryField[str]

    _method = 'GET'

    def get_url(self, dumped_fields: dict) -> str:
        return get_url_from_db()


request = MyRequest(item_id=1, item_param='foo')
response = request.send()
```

### Клиент

```py
import os
from happy_api import BaseRequest, HeaderField, SyncClient, PathField, QueryField


class MyClient(SyncClient):
    DEFAULT_BASE_URL = 'https://api.server'


class MyBaseRequest(BaseRequest):
    api_key: HeaderField[str]

    _sync_client_class = MyClient


class MyRequest(MyBaseRequest):
    item_id: PathField[int]
    item_param: QueryField[str]

    _url = '{item_id}/endpoint'
    _method = 'GET'


with MyClient(api_client=os.environ["API_KEY"]).set_default():
    request = MyRequest(item_id=1, item_param='foo')
    response = request.send()
```

## Как развернуть local-окружение

Вам понадобятся приложения Git, Docker и Docker Compose. Инструкции по их установке ищите на официальных сайтах:

- [Install Docker Desktop](https://www.docker.com/get-started/)
- [Install Docker Compose](https://docs.docker.com/compose/install/)

Клонируйе репозиторий на свой компьютер:

```bash
git clone https://gitlab.dvmn.org/dvmn-open-source-dev-tools/api-tools.git
```

В репозитории используются хуки pre-commit, чтобы автоматически запускать линтеры и автотесты.
Перед началом разработки установите [pre-commit package manager](https://pre-commit.com/).

В корне репозитория запустите команду для настройки хуков:

```shell
$ pre-commit install
```

В последующем при коммите автоматически будут запускаться линтеры и автотесты. Есть линтеры будет недовольны, или
автотесты сломаются, то коммит прервётся с ошибкой.

## Как установить python-пакет

В качестве менеджера пакетов используется [Poetry](https://python-poetry.org/docs/).

Конфигурационные файлы Poetry `pyproject.toml` и `poetry.lock` проброшены в контейнер в виде volume, поэтому изменения
зависимостей внутри контейнера попадают и наружу в git-репозиторий.

Вот пример как добавить в зависимости библиотеку `pydantic-settings`:

```shell
$ docker compose run --rm api-tools poetry add pydantic
```

В проекте помимо основных `pyproject.toml` и `poetry.lock` существуют так же два варианта этих файлов для тестов -
минимальный и максимальный
Минимальная содержит python 3.10, pydantic==1.10 и httpx==0.24.1.
Максимальная соответственно python 3.12, pydantic v2 и httpx==0.27.
Не забудьте добавлять новые пакеты и в них тоже. При чем с учетом минимальной и максимальной версии для данного пакета,
которые собираетесь поддерживать в проекте.

```shell
$ docker compose run --rm api-tools-min poetry add pydantic==1.10
$ docker compose run --rm api-tools-max poetry add pydantic==^2.7
```

Конфигурационные файлы `pyproject.toml` и `poetry.lock` обновятся не только внутри контейнера, но и в репозитории
благодаря настроенным docker volumes. Осталось только закоммитить изменения.

Чтобы все новые контейнеры также получали свежий набор зависимостей не забудьте обновить докер-образ:

```shell
$ docker compose build
```

Аналогичным образом можно удалять python-пакеты:

```shell
$ docker compose run --rm api-tools poetry remove pydantic
```

### Как запустить линтеры Python

Линтеры запускаются в отдельном docker-контейнере, а код подключается к нему с помощью volume. Например, чтобы проверить
линтером код в каталоге `api_tools` запустите команду:

```shell
$ docker compose run --rm py-linters flake8 /happy_api/
[+] Building 0.0s (0/0)
[+] Building 0.0s (0/0)
/happy_api/base_request:23:121: E501 line too long (148 > 120 characters)
1
```

Цифра в конце `1` -- это количество найденных линтером ошибок форматирования кода.

### Как запустить тесты

В проекте используется тестирование для двух версий среды - минимальная и максимальная.
Запустить их можно соответственно командами:

```shell
$ docker compose run --rm api-tools-min pytest
$ docker compose run --rm api-tools-max pytest
```

## Поддерживаемые версии Python и зависимостей

Поддерживаются:

- [Python](https://www.python.org/downloads/) 3.10 и старше
- [pydantic](https://pypi.org/project/pydantic/#history) 1.10.0 и старше
- [httpx](https://pypi.org/project/httpx/#history) 0.24.1 и старше

## Документация

...

## Разработчикам библиотеки

Инструкции и справочная информация для разработчиков библиотеки собраны в отдельном
документе [CONTRIBUTING.md](CONTRIBUTING.md).
