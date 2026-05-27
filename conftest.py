from selenium import webdriver
import pytest
from pages.shop_page import ShopPage
from pages.shop_cart_page import ShopCartPage
from pages.category_desk import CategoryDesk
from pages.product_page import ProductPage


@pytest.fixture()
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    return chrome_driver


@pytest.fixture()
def shop_page(driver):
    return ShopPage(driver)


@pytest.fixture()
def shop_cart_page(driver):
    return ShopCartPage(driver)


@pytest.fixture()
def category_desk(driver):
    return CategoryDesk(driver)


@pytest.fixture()
def product_page(driver):
    return ProductPage(driver)


@pytest.fixture()
def add_product_to_cart(shop_page):
    shop_page.open_page()
    shop_page.add_item_to_cart()
