from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class MainPage(BasePage):
    URL = "http://ru.stardewvalleywiki.com"

    SEARCH_INPUT = (By.NAME, "search")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "input[type='submit']")
    LOGO = (By.CSS_SELECTOR, "#p-logo a")
    CONTENT = (By.CSS_SELECTOR, "#mw-content-text")

    def open_main(self):
        self.open(self.URL)

    def search(self, query):
        search_input = self.find(self.SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(query)
        self.click(self.SEARCH_BUTTON)

    def is_logo_visible(self):
        return self.find(self.LOGO).is_displayed()

    def is_content_visible(self):
        return self.find(self.CONTENT).is_displayed()
