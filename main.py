from pprint import pprint

from happy_api import BaseRequest


class LoginResponse(BaseRequest):
    detail: str


class LoginRequest(BaseRequest):
    email: str
    password: str

    _url = "https://dev-proxys-main-confident-dubinsky.sirius-k8s.dvmn.org/frontend-api/user/login"
    _method = "POST"
    _response_model = LoginResponse

response = LoginRequest(email="admin@admin.ru", password="qwerty123").send().parse_response()
pprint(response)
