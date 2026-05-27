def test_header_title(add_product_to_cart, shop_cart_page):
    shop_cart_page.open_page()
    shop_cart_page.check_page_header_title_item()


def test_quantity_items_to_cart(add_product_to_cart, shop_cart_page):
    shop_cart_page.open_page()
    shop_cart_page.check_position_quantity()


def test_remove_item_from_cart(add_product_to_cart, shop_cart_page):
    shop_cart_page.open_page()
    shop_cart_page.remove_item()
