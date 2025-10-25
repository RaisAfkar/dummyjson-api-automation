import allure
import pytest_check as check

class CartValidator:

    def validate_product_totals(self, products):

        mismatches= []
        for product in products:
            product_id = product.get("id")
            price = product.get("price")
            qty = product.get("quantity")
            disc = product.get("discountPercentage")

            expected_total = round(price * qty,2)
            expected_discounted = round(expected_total - (disc / 100 * expected_total),2)

            actual_total = round(product.get("total"),2)
            actual_discounted = round(product.get("discountedTotal"),2)

            if expected_total != actual_total and expected_discounted != actual_discounted:
                mismatches.append({
                    "id": product_id,
                    "expected_total": expected_total,
                    "actual_total": actual_total,
                    "expected_discounted": expected_discounted,
                    "actual_discounted": actual_discounted
                })
        
        if mismatches:
            allure.attach(
                str(mismatches),
                name="Product Mismatch Details",
                attachment_type=allure.attachment_type.JSON
            )

        check.is_true(
            len(mismatches) == 0,
            f"BUG: Found mismatched products: {mismatches}"
        )
