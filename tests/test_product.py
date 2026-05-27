def test_title_product(product_page):
    product_page.open_page()
    product_page.check_title_product()


def test_add_to_cart(product_page):
    product_page.open_page()
    product_page.add_product_cart()


def test_increase_quantity(product_page):
    product_page.open_page()
    product_page.increase_quantity()
