from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

title_component = (By.TAG_NAME, 'h1')
add_to_cart_component = (By.ID, 'add_to_cart')
my_cart_quantity_component = (By.CLASS_NAME, 'my_cart_quantity')
quantity_component = (By.CLASS_NAME, 'float_left')


class ProductPage(BasePage):
    page_url = '/furn-9999-office-design-software-7?category=9'

    def check_title_product(self):
        title = self.find(title_component)
        assert title.text == 'Office Design Software'

    def add_product_cart(self):
        add_to_cart = self.find(add_to_cart_component)
        add_to_cart.click()
        WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(my_cart_quantity_component))

    def increase_quantity(self):
        increase_quantity = self.find(quantity_component)
        increase_quantity.click()
        self.driver.implicitly_wait(5)
        add_to_cart = self.find(add_to_cart_component)
        add_to_cart.click()
        my_cart_quantity = (WebDriverWait(self.driver, 30).until
                            (EC.visibility_of_element_located(my_cart_quantity_component)))
        assert my_cart_quantity.text == '2'
