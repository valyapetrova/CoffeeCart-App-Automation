from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MenuPage:
    ESPRESSO = (By.XPATH, '//div[@data-test="Espresso"]')
    CHECKOUT = (By.XPATH, '//button[@data-test="checkout"]')

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get("https://coffee-cart.app/")
        return self

    # helpers
    def text_of(self, locator) -> str:
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # page actions
    def amount_from_checkout(self) -> float:
        # "Total: $30.00" -> 30.00 
        text = self.text_of(self.CHECKOUT)
        parts = text.split("$")
        return float(parts[-1].strip()) if len(parts) > 1 else 0.0

    def add_espresso(self):
        self.click(self.ESPRESSO)
        return self

    def wait_total_equals(self, expected: float):
        self.wait.until(lambda d: round(self.amount_from_checkout(), 2) == round(expected, 2))
        return self