def test_first_product_is_sku_001(products):
    assert products[0]["sku"] == "SKU-001"


def test_every_product_has_price(products):
    for item in products:
        assert item["unit_price"] != ""
