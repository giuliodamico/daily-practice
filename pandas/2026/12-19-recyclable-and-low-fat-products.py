"""
Title: Recyclable and Low Fat Products
Date: 2026-12-19
Category: pandas
Source: https://leetcode.com/problems/recyclable-and-low-fat-products/
Difficulty: Easy

Problem: Return the product_id of every product that is both low fat
(low_fats == 'Y') and recyclable (recyclable == 'Y'), in any order.

Approach: Boolean mask combining the two conditions with &, then keep only
the product_id column as a DataFrame (double brackets).

Complexity: time O(n), space O(n) for the mask and the result.
"""
import pandas as pd


def find_products(products: pd.DataFrame) -> pd.DataFrame:
    mask = (products["low_fats"] == "Y") & (products["recyclable"] == "Y")
    return products.loc[mask, ["product_id"]]


if __name__ == "__main__":
    # Tests: CI runs this file, so every assert here must pass.
    products = pd.DataFrame(
        {
            "product_id": [0, 1, 2, 3, 4],
            "low_fats": ["Y", "Y", "N", "Y", "N"],
            "recyclable": ["N", "Y", "Y", "Y", "N"],
        }
    )
    result = find_products(products)
    assert list(result.columns) == ["product_id"]
    assert sorted(result["product_id"]) == [1, 3]

    # No product matches: empty result, column kept.
    none = find_products(products[products["low_fats"] == "N"])
    assert none.empty and list(none.columns) == ["product_id"]

    print("All tests passed.")
