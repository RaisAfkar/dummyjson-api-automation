import allure,pytest,time
import pytest_check as check
from jsonschema import validate, FormatChecker
from utils.load_data import LoadData

@allure.feature("Product API")
class TestProductAPI:

    @allure.story("Get All Product")
    @pytest.mark.api
    def test_get_all_product(self, add_schema, add_service):

        with allure.step("Send Get request to /products"):
            start = time.perf_counter()
            response = add_service["product"].get_all_product()
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("Validate response schema"):
            schema = add_schema["product"].array_product_schema()
            validate(instance=res_json, schema=schema, format_checker=FormatChecker())
        
        with allure.step("Validate reponse status code"):
            assert response.status_code == 200
        
        with allure.step("Validate total product"):
            assert res_json["total"] == 194
    
    @pytest.mark.parametrize("id_product", LoadData.data_loader("data_test.json")["single_product"])
    @pytest.mark.api
    @allure.story("Get Single Product By Id")
    def test_get_single_product(self, add_schema, add_service, id_product):

        with allure.step("Send GET request to /products/id"):
            start = time.perf_counter()
            response = add_service["product"].single_product(id_product["id"])
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        if id_product["id"] == 10:
            with allure.step("validate response schema"):
                schema = add_schema["product"].single_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                actual_title = res_json["title"]
                check.equal(
                    id_product["expected_title"],
                    actual_title,
                    f"BUG: Expected: {id_product["expected_title"]}, got: {actual_title}"
                )
        elif id_product["id"] == 195:
            with allure.step("Validate response status code"):
                assert response.status_code == 404
            
            with allure.step("Validate response body"):
                message = res_json["message"]
                check.equal(
                    id_product["expected_message"],
                    message,
                    f"BUG: Expected: {id_product["expected_message"]}, got: {message}"
                )
    
    @pytest.mark.parametrize("keyword", LoadData.data_loader("data_test.json")["search_product"])
    @pytest.mark.api
    @allure.story("Search Product")
    def test_get_search_product(self, keyword, add_schema, add_service):

        with allure.step("Send GET request to products/search?q=product"):
            start = time.perf_counter()
            response = add_service["product"].get_search_product(keyword)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )

        if keyword == "phone":
            with allure.step("Validate response schema"):
                schema = add_schema["product"].array_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                assert any("phone" in p["title"].lower() for p in res_json["products"])
        
        elif keyword == "shirt":
            with allure.step("Validate response schema"):
                schema = add_schema["product"].array_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                assert all("mens-shirts" == p["category"].lower() for p in res_json["products"])
        
        elif keyword == "lipstick":
            with allure.step("Validate response schema"):
                schema = add_schema["product"].array_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                assert res_json["products"][0]["id"] == 4
    
    @pytest.mark.parametrize("sort", LoadData.data_loader("data_test.json")["sort_product"])
    @pytest.mark.api
    @allure.story("Sort Product")
    def test_sort_product(self, sort, add_schema, add_service):
        
        with allure.step("Send GET request to /products?sortBy=field&order=asc/desc"):
            start = time.perf_counter()
            response = add_service["product"].get_sort_product(
                sort["sortBy"],
                sort["order"]
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )

        if sort.get("sortBy", "") == "price":
            with allure.step("Validate response schema"):
                schema = add_schema["product"].array_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                actual_price_first_product = res_json["products"][0]["price"] 
                check.equal(
                    sort["expected_price"],
                    actual_price_first_product,
                    f"BUG: Expected: {sort["expected_price"]}, got: {actual_price_first_product}"
                )
        else:
            with allure.step("Validate response schema"):
                schema = add_schema["product"].array_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                actual_id_first_product = res_json["products"][0]["id"] 
                check.equal(
                    sort["expected_id"],
                    actual_id_first_product,
                    f"BUG: Expected: {sort["expected_id"]}, got: {actual_id_first_product}"
                )
    
    @pytest.mark.api
    @allure.story("Add new product")
    def test_add_product(self, add_schema, add_service):
        
        with allure.step("Send POST requets to /products/add"):
            data = LoadData.data_loader("data_test.json")["add_product"]
            start = time.perf_counter()
            response = add_service["product"].add_product(data)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("validate response status code"):
            assert response.status_code == 201
        
        with allure.step("Validate response body"):
            assert res_json["title"] == "Step by Step To Be Advance QA Engineer"
            assert "id" in res_json
        
    @pytest.mark.parametrize("delete", LoadData.data_loader("data_test.json")["delete_product"])
    @pytest.mark.api
    @allure.story("Delete Product")
    def test_delete_product(self, delete, add_schema, add_service):

        with allure.step("Send DELETE request to /products/id_product"):
            start = time.perf_counter()
            response = add_service["product"].delete_product(delete["id"])
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )

        if delete["id"] == 1:
            with allure.step("Validate response schema"):
                schema = add_schema["product"].delete_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response status code"):
                assert response.status_code == 200
            
            with allure.step("Validate response body"):
                actual_result = res_json["isDeleted"]
                expected_result = delete["expected_result_delete"]
                check.equal(
                    expected_result,
                    actual_result,
                    f"BUG: Expected: {expected_result}, got: {actual_result}"
                )
                assert "deletedOn" in res_json
        
        else:
            with allure.step("Validate response status code"):
                assert response.status_code == 404
            
            with allure.step("Validate response body"):
                actual_message = res_json["message"]
                expected_message = delete["expected_message"]
                check.equal(
                    actual_message,
                    expected_message,
                    f"BUG: Expected: {expected_message}, got: {actual_message}"
                )
    
    @pytest.mark.api
    @allure.story("Update Product")
    def test_update_product(self, add_schema, add_service):

        with allure.step("Send PUT request to /products/id_product"):
            update = LoadData.data_loader("data_test.json")["update_product"]
            start = time.perf_counter()
            response = add_service["product"].update_product(
                update["id"],
                update["title"],
                update["price"],
                update["stock"]
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name="Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        with allure.step("Validate response schema"):
            schema = add_schema["product"].update_product_schema()
            validate(instance=res_json, schema=schema, format_checker=FormatChecker())
        
        with allure.step("Validate response status code"):
            assert response.status_code == 200
        
        with allure.step("Extract actuals value"):
            actuals = {
                "title" : res_json["title"],
                "price" : res_json["price"],
                "stock" : res_json["stock"]
            }
        
        with allure.step("Validate response body"):
            with allure.step("Validate title value"):
                check.equal(
                    update["expected_title"],
                    actuals["title"],
                    f"BUG: Expected: {update["expected_title"]}, got: {actuals["title"]}"
                )
            with allure.step("Validate title value"):
                check.equal(
                    update["expected_price"],
                    actuals["price"],
                    f"BUG: Expected: {update["expected_price"]}, got: {actuals["price"]}"
                )
            
            with allure.step("Validate title value"):
                check.equal(
                    update["expected_stock"],
                    actuals["stock"],
                    f"BUG: Expected: {update["expected_stock"]}, got: {actuals["stock"]}"
                )

