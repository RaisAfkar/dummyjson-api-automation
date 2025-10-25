import allure, pytest,time
import pytest_check as check
from utils.load_data import LoadData
from config.config import USERNAME, PASSWORD
from jsonschema import validate, FormatChecker

@allure.feature("Auth API")
class TestAuthAPI:

    @pytest.mark.api
    @allure.story("Login Valid Credential")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self, add_service, add_schema):
        
        with allure.step("Send POST request to Login"):
            start = time.perf_counter()
            response = add_service["auth"].login(USERNAME, PASSWORD)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        with allure.step("Validate response schema"):
            schema = add_schema["auth"].login_schema()
            validate(instance=res_json, schema=schema, format_checker=FormatChecker())
        
        with allure.step("Validate response status code"):
            assert response.status_code == 200
        
        with allure.step("Validate response body"):
            assert "accessToken" in res_json
            assert res_json["username"] == "emilys"

    @pytest.mark.api
    @allure.story("Login Invalid Credential")
    def test_login_failed(self, add_service):

        with allure.step("Send Post request to Login"):
            data = LoadData.data_loader("data_test.json")["invalid_user"]
            start = time.perf_counter()
            response = add_service["auth"].login(
                data["username"],
                data["password"]
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        with allure.step("Validate response status code"):
            assert response.status_code == 400

        with allure.step("Validate response body message"):
            assert res_json["message"].lower() == "invalid credentials"

    @pytest.mark.api
    @allure.story("Get Authenticated User")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_authenticated_user(self, add_service):
        
        with allure.step("Send Get request with Authorization"):
            start = time.perf_counter()
            response = add_service["auth"].get_user_info()
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )

        with allure.step("Validate response status code"):
            assert response.status_code == 200
        
        with allure.step("Validate response body"):
            assert res_json["username"] == "emilys"
            assert res_json["company"]["title"].lower() == "sales manager"
