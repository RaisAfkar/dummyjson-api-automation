import pytest,allure,time
import pytest_check as check
from utils.load_data import LoadData
from jsonschema import validate, FormatChecker

@allure.feature("Users API")
class TestAPIUsers:

    @pytest.mark.parametrize("data_user", LoadData.data_loader("data_test.json")["search_user"])
    @pytest.mark.api
    @allure.story("Search User By ID")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_user(self, data_user, add_service, add_schema):

        with allure.step("Send GET request to Search User"):
            start = time.perf_counter()
            response = add_service["user"].search_user(data_user["id"])
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        user_id = data_user.get("id","")

        if user_id == 200:
            with allure.step("Validate response schema"):
                schema = add_schema["user"].add_user_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())

            with allure.step("Validate response code"):
                assert response.status_code == 200

            with allure.step("Validate expected username == actual username"):
                actual_username = res_json.get("username")
                check.equal(
                    data_user["expected_username"],
                    actual_username,
                    f"BUG: Expected: {data_user["expected_username"]}, but got: {actual_username}"
                )
        
        else:
            with allure.step("Validate Negative case"):
                assert response.status_code == 404
                assert res_json["message"] == data_user["expected_message"]
    
    @pytest.mark.parametrize("users", LoadData.data_loader("data_test.json")["all_users"])
    @pytest.mark.api
    @allure.story("Get all users")
    def test_get_all_users(self, users, add_service, add_schema):

        with allure.step("Send GET Request to fetch all users"):
            start = time.perf_counter()
            response = add_service["user"].get_all_user(
                users["limit"],
                users["skip"]
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        limit = users.get("limit","")

        if response.status_code == 200:
            with allure.step("Validate response schema"):
                schema = add_schema["user"].add_array_user_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            if limit == 208:
                with allure.step("Validate reesponse body"):
                    check.is_true(
                        len(res_json["users"]) == res_json["limit"],
                    )
            
            elif limit == 150:
                with allure.step("Validate reesponse body"):
                    check.equal(len(res_json["users"]),res_json["limit"])
                    check.equal(res_json["limit"], 108)
                    check.equal(res_json["users"][0]["id"], 101)
    
    @pytest.mark.parametrize("add_user", LoadData.data_loader("data_test.json")["add_users"])
    @pytest.mark.api
    @allure.story("Add a new user")
    def test_add_new_user(self, add_user, add_service):

        with allure.step("Send POST request to fetch Add a new user"):
            start = time.perf_counter()
            response = add_service["user"].add_new_users(add_user)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        age = add_user.get("age","")

        if age == 66:
            with allure.step("Validate response body and status code"):
                check.equal(response.status_code, 201)
                check.is_true("id" in res_json)
                check.equal(res_json["firstName"], add_user["firstName"])
                check.equal(res_json["lastName"], add_user["lastName"])
                check.equal(res_json["age"], add_user["age"])
        else:
            with allure.step("Validate response status code"):
                check.equal(
                    response.status_code, 
                    400,
                    f"BUG: Value of'age' should be of type integer"
                )
    
    @pytest.mark.parametrize("update_user", LoadData.data_loader("data_test.json")["update_users"])
    @pytest.mark.api
    @allure.story("Update a user")
    def test_update_user(self, update_user, add_service):

        with allure.step("Send PUT Request to fetch Update a user"):
            object_update = update_user["items_update"]
            start = time.perf_counter()
            response = add_service["user"].update_user(
                update_user["user_id"],
                object_update
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        user_id = update_user.get("user_id","")

        if user_id == 208:
            with allure.step("Validate response status code and body"):
                check.equal(response.status_code, 200)
                check.equal(res_json["firstName"], object_update["firstName"])
                check.equal(res_json["lastName"], object_update["lastName"])
        else:
            with allure.step("Validate response status code and body"):
                check.equal(response.status_code, 404)
                check.equal(res_json["message"], update_user["expected_message"])
    
    @pytest.mark.parametrize("delete", LoadData.data_loader("data_test.json")["delete_user"])
    @pytest.mark.api
    @allure.story("Delete a user")
    def test_delete_user(self, delete, add_schema, add_service):

        with allure.step("Send DELETE request to fetch Delete a user"):
            user = delete["user_id"]
            start = time.perf_counter()
            response = add_service["user"].delete_user(user)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name= "Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        if user == 208:
            with allure.step("Validate response schema"):
                schema = add_schema["user"].delete_user_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())

            with allure.step("Validate response status code and response body"):
                check.equal(response.status_code, 200)
                check.is_true(res_json["isDeleted"] == True)
                check.is_true("deletedOn" in res_json)
        
        else:
            with allure.step("Validate response status code and response body"):
                check.equal(response.status_code, 404)
                check.equal(delete["expected_message"], res_json["message"])