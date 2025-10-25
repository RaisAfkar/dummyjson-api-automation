import pytest, allure, json, time
import pytest_check as check
from utils.load_data import LoadData
from jsonschema import validate, FormatChecker

@allure.feature("Cart API")
class TestCartAPI:

    @allure.story("Add New Cart")
    @pytest.mark.parametrize("add_cart", LoadData.data_loader("data_test.json")["cart"])
    def test_add_new_cart(self, add_cart, add_schema, add_service):

        with allure.step("Send POST request to add new cart"):
            start = time.perf_counter()
            response = add_service["cart"].add_new_cart(add_cart)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        user_id = add_cart.get("userId","")

        if response.status_code == 201:
            with allure.step("Validate response schema"):
                schema = add_schema["cart"].add_cart_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())

            if user_id == 1:
                with allure.step("Extract actuals value from response"):
                    actuals = {
                    "value_id" : [p.get("id") for p in res_json["products"]],
                    "value_title" : [p.get("title") for p in res_json["products"]],
                    "value_quantity": [p.get("quantity") for p in res_json["products"]]
                    }
                
                with allure.step("Validate product Id with multiple product in the Cart"):
                    check.equal(
                        add_cart["expected_id"],
                        actuals["value_id"],
                        f"BUG: Expected: {add_cart["expected_id"]}, but got: {actuals["value_id"]}"
                    )

                with allure.step("Validate product Title with multiple product in the Cart"):
                    check.equal(
                        add_cart["expected_title"],
                        actuals["value_title"],
                        f"BUG: Expected: {add_cart["expected_title"]}, but got: {actuals["value_title"]}"
                    )
                
                with allure.step("Validate product Quantity with multiple product in the Cart"):
                    check.equal(
                        add_cart["expected_quantity"],
                        actuals["value_quantity"],
                        f"Expected: {add_cart["expected_quantity"]}, but got: {actuals["value_quantity"]}"
                    )
        
        elif response.status_code == 400:
            if user_id == 2:
                with allure.step("Validate negative case with hit API without product in the cart"):
                    assert res_json["message"] == add_cart["expected_message"]
            
            elif user_id == 0: 
                with allure.step("Validate negative case with hit API userId = 0"):
                    assert res_json["message"] == add_cart["expected_message"]
        
    @pytest.mark.parametrize("all_cart", LoadData.data_loader("data_test.json")["all_cart"])
    @pytest.mark.api
    @allure.story("Get all carts")
    @allure.title("Validate response body with Query Params Limit and Skip")
    def test_get_all_cart(self, all_cart, add_schema, add_service):

        with allure.step("Send GET request to /carts"):
            start = time.perf_counter()
            response = add_service["cart"].get_all_carts(
                all_cart["limit"],
                all_cart["skip"]
            )
            check.equal(response.status_code, 200, f"Expected response code : 200, got: {response.status_code}")
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        if response.status_code == 200:
             with allure.step("Validate response schema"):
                schema = add_schema["cart"].cart_schema()
                validate(instance=res_json,schema=schema, format_checker=FormatChecker())
        
                if all_cart.get("limit","") == 50:
                    
                    with allure.step("Extect actuals value from response json"):
                        actuals = {
                            "limit" : res_json["limit"],
                        }
                
                    with allure.step("Validate response body"):
                            
                        with allure.step("Validate value limit"):
                            check.equal(
                                all_cart["expected_limit"],
                                actuals["limit"],
                                f"BUG: Expected = {all_cart["expected_limit"]} != Actual = {actuals["limit"]}"
                            )
            
                elif all_cart.get("limit","") == 20:
                    
                    with allure.step("Extect actuals value from response json"):
                        actuals = {
                            "limit" : res_json["limit"],
                            "skip" : res_json["skip"],
                            "first_id" : res_json["carts"][0]["id"]
                        }
                
                    with allure.step("Validate value limit"):
                            check.equal(
                                all_cart["expected_limit"],
                                actuals["limit"],
                                f"BUG: Expected = {all_cart["expected_limit"]} != Actual = {actuals["limit"]}"
                            )
                            
                    with allure.step("Validate value Skip"):
                            check.equal(
                                all_cart["expected_skip"],
                                actuals["skip"],
                                f"BUG: Expected = {all_cart["expected_skip"]} != Actual = {actuals["skip"]}"
                            )
                            
                    with allure.step("Validate value first cart id"):
                            check.equal(
                                all_cart["expected_first_id"],
                                actuals["first_id"],
                                f"BUG: Expected = {all_cart["expected_first_id"]} != Actual = {actuals["first_id"]}"
                            )
    
    @pytest.mark.parametrize("user_id", LoadData.data_loader("data_test.json")["cart_by_user"])
    @pytest.mark.api
    @allure.story("Get carts by a user")
    def test_get_carts_by_user(self, user_id, add_schema, add_service):

        with allure.step("Send GET request to fetch carts by a user"): 
            start = time.perf_counter()
            response = add_service["cart"].get_cart_by_user_id(user_id["userId"])
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
        
        if response.status_code == 200:
            with allure.step("Validate response schema"):
                schema = add_schema["cart"].cart_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            if user_id.get("userId","") == 67:
                with allure.step("Validate response status code"):
                    check.equal(
                        response.status_code, 200, f"Expected: 200 ok from GET /carts/user/user_id"
                    )
                
                with allure.step("Extract actual value from response body"):
                    actuals = {
                        "id" : [p.get("id") for p in res_json["carts"]],
                        "product_id" : [p.get("id") for cart in res_json["carts"] for p in cart["products"]],
                        "products_title" : [p.get("title") for cart in res_json["carts"] for p in cart["products"]],
                        "product_price" : [p.get("price") for cart in res_json["carts"] for p in cart["products"]]
                    }
                
                with allure.step("Validate response body"):
                    with allure.step("Validate response body cart id"):
                        check.equal(
                            user_id["expected_id"],
                            actuals["id"],
                            f"BUG: Expected: {user_id["expected_id"]} != Actuals: {actuals["id"]}"
                        )

                    with allure.step("Validate response body products id"):
                        check.equal(
                            user_id["expected_products_id"],
                            actuals["product_id"],
                            f"BUG: Expected: {user_id["expected_products_id"]} != Actuals: {actuals["product_id"]}"
                        )
                    
                    with allure.step("Validate response body products title"):
                        check.equal(
                            user_id["expected_products_title"],
                            actuals["products_title"],
                            f"BUG: Expected: {user_id["expected_products_title"]} != Actuals: {actuals["products_title"]}"
                        )
                    
                    with allure.step("Validate response body products price"):
                        check.equal(
                            user_id["expected_product_price"],
                            actuals["product_price"],
                            f"BUG: Expected: {user_id["expected_product_price"]} != Actuals: {actuals["product_price"]}"
                        )
            else:
                with allure.step("Validate response status code"):
                    check.is_true(
                        response.status_code == 404,
                        f"BUG: Expected: 404, cart with the userId '{user_id["userId"]}' is not exist in the database, got response: {response.status_code}"
                    )
        
    @pytest.mark.parametrize("update", LoadData.data_loader("data_test.json")["update_cart"])
    @pytest.mark.test
    @allure.story("Update a cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_update_product(self, update, add_schema, add_service):

        with allure.step("Send PUT request to fetch update product"):
            data = {
                "products" : update["products"]
            }
            start = time.perf_counter()
            response = add_service["cart"].update_cart(
                update["cart_id"],
                data
            )
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type = allure.attachment_type.TEXT
            )
            
        if update.get("cart_id","") == 5:
            with allure.step("Validate response status code"):
                check.equal(
                    response.status_code, 200, f"BUG: Expected: 200 ok, actual: {response.status_code}"
                )

            with allure.step("validate response schema"):
                schema = add_schema["cart"].add_cart_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())

            with allure.step("Extract Expected and actual value from response body"):
                expected = {
                    "total" : sum([p.get("total") for p in res_json["products"]]),
                    "discounted_total" : sum([p.get("discountedPrice") for p in res_json["products"]]),
                    "user_id" : update["user_id"],
                    "total_product" : update["total_product"],
                    "total_quantity" : sum([p.get("quantity") for p in res_json["products"]]),
                }

                actuals = {
                    "total" : res_json["total"],
                    "discounted_total" : res_json["discountedTotal"],
                    "user_id" : res_json["userId"],
                    "total_product" : res_json["totalProducts"],
                    "total_quantity" : res_json["totalQuantity"]
                }
            
            with allure.step("Validate value response body"):
                check.equal(
                    expected,
                    actuals,
                    f"BUG: Expected != Actuals"
                )
        elif update.get("cart_id","") == 50:
            with allure.step("Validate response status code"):
                check.equal(
                    response.status_code,
                    404,
                    F"BUG: Expected: 404, the product_id '{update["products"][0]["id"]}' is not exist in the database, got: {response.status_code}"
                )
        
        elif update.get("cart_id","") == 3:
            with allure.step("Validate response status code"):
                check.equal(
                    response.status_code,
                    400,
                    f"BUG: Expected: 400, got: {response.status_code}"
                )
            
            with allure.step("Validate message value in response body"):
                check.equal(
                    update["message"],
                    res_json["message"],
                    f"BUG: Expected: {update["message"]}, got: {res_json["message"]}"
                )
        
        else:
            with allure.step("Validate response status code"):
                check.equal(
                    response.status_code,
                    404,
                    f"BUG: Expected: 404, got: {response.status_code}"
                )
            
            with allure.step("Validate message value in response body"):
                check.equal(
                    update["message"],
                    res_json["message"],
                    f"BUG: Expected: {update["message"]}, got: {res_json["message"]}"
                )
    
    @pytest.mark.parametrize("cartId", LoadData.data_loader("data_test.json")["single_cart"])
    @pytest.mark.api
    @allure.story("Get a single cart")
    def test_get_single_cart(self, cartId, add_schema, add_service, add_validator):

        with allure.step("Send GET request to fetch Get a single cart"):
            start = time.perf_counter()
            response = add_service["cart"].get_cart_by_cart_id(cartId)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        if cartId == 13:
            with allure.step("Validate response status code"):
                check.is_true(response.status_code == 200, f"Bug: Expected 200 ok, but got: {response.status_code}")
            
            with allure.step("Validate response schema"):
                schema = add_schema["cart"].add_cart_product_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate totals and discounted totals for each product"):
                add_validator["cart"].validate_product_totals(res_json["products"])
                
        elif cartId == 51:
            with allure.step("Validate response status code"):
                check.is_true(response.status_code == 404, f"Bug: Expected 200 ok, but got: {response.status_code}")
            
            with allure.step("Validate response body message"):
                assert res_json["message"] == "Cart with id '51' not found", f"Message does not match, message: {res_json["message"]}"
    
    @pytest.mark.parametrize("delete", LoadData.data_loader("data_test.json")["delete_cart"])
    @pytest.mark.api
    @allure.step("Delete Cart By Id")
    def test_delete_cart(self, delete, add_schema, add_service):

        with allure.step("Send Request DELETE to fetch Delete a cart"):
            start = time.perf_counter()
            response = add_service["cart"].delete_cart(delete)
            res_json = response.json()
            elapsed = time.perf_counter() - start
            allure.attach(
                f"{elapsed:.3f} seconds",
                name = "Response Time",
                attachment_type=allure.attachment_type.TEXT
            )
        
        if delete == 1:
            with allure.step("Validate response status code"):
                check.is_true(response.status_code == 200)
            
            with allure.step("Validate response schema"):
                schema = add_schema["cart"].cart_delete_schema()
                validate(instance=res_json, schema=schema, format_checker=FormatChecker())
            
            with allure.step("Validate response body"):
                check.is_true(res_json["isDeleted"] == True)
        
        else:
            with allure.step("Validate response status code"):
                check.is_true(response.status_code == 404, f"Bug: Expected 200 ok, but got: {response.status_code}")
            
            with allure.step("Validate response body message"):
                assert res_json["message"] == "Cart with id '51' not found", f"Message does not match, message: {res_json["message"]}"