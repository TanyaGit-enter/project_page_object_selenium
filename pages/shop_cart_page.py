from selenium.webdriver.common.by import By

from pages.base_page import BasePage

header_title_item = (By.TAG_NAME, 'h6')
quantity_control = (By.CSS_SELECTOR, '.quantity')
remove_link = (By.CSS_SELECTOR, '.js_delete_product')
info_text = (By.CSS_SELECTOR, '.alert-info')


class ShopCartPage(BasePage):
    page_url = '/cart'

    def check_page_header_title_item(self):
        header_title = self.find(header_title_item)
        header_title_text = header_title.text
        assert header_title_text == 'Customizable Desk (Steel, White)', \
            f'Expected header: Customizable Desk (Steel, White)\n Actual header: {header_title_text}'

    def check_position_quantity(self):
        quantity = self.find(quantity_control)
        current_value = quantity.get_attribute("value")
        current_int = int(current_value)
        assert 1 == current_int

    def remove_item(self):
        remove_button = self.find(remove_link)
        remove_button.click()
        alert_element = self.find(info_text)
        alert_text = alert_element.text
        assert alert_text == 'Your cart is empty!'
