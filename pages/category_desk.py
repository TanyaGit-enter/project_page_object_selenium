from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

category = (By.CLASS_NAME, 'd-inline-block')
product_component = (By.CLASS_NAME, "oe_product")
first_product_text = (By.CLASS_NAME, 'text-primary')
filter_component = (By.ID, '1-1')
table_component = (By.CLASS_NAME, 'mb-2')




class CategoryDesk(BasePage):
    page_url = '/category/desks-1'

    def check_bread_crumb_desk(self):
        category_block = self.find(category)
        category_text = category_block.text
        assert category_text == 'Desks'

    def list_all_items(self):
        products = self.find_all(product_component)
        assert len(products) > 0, 'No products found'

        first_product = products[0].find_element(*first_product_text).text
        assert first_product == 'Customizable Desk'

    def filter(self):
        filter_steel = self.find(filter_component)
        filter_steel.click()
        WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(table_component))
