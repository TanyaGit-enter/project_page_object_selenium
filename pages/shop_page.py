from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


item_customizable_desk = (By.CSS_SELECTOR, 'img[alt*="Customizable Desk"]')
add_to_cart_button = (By.CSS_SELECTOR, ".a-submit")
press_continue_shopping = (By.CSS_SELECTOR, ".btn-secondary")
my_cart_quantity = (By.CSS_SELECTOR, ".my_cart_quantity")


class ShopPage(BasePage):

    def add_item_to_cart(self):
        immage_element = self.find(item_customizable_desk)
        shop_cart = self.find(add_to_cart_button)
        actions = ActionChains(self.driver)
        actions.move_to_element(immage_element)
        actions.move_to_element(shop_cart)
        actions.click(shop_cart)
        actions.perform()
        self.driver.implicitly_wait(5)
        button_continue = self.find(press_continue_shopping)
        button_continue.click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(my_cart_quantity))
