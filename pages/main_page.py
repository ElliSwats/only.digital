import allure
from locators import Locators
from pages.base_page import BasePage

page_loc = Locators


class MainPage(BasePage):
    @allure.step('Принятие cookies и скролл до конца страницы')
    def accept_page_cookie_scroll_to_end_page(self):
        self.download_wait_by_visible(page_loc.coockie_button)
        self.download_wait_by_clickable(page_loc.coockie_button)
        self.find_element(page_loc.coockie_button)
        self.click_by_element(page_loc.coockie_button)
        self.invisible_element(page_loc.coockie_button)
        self.scroll()
        self.download_wait_by_visible(page_loc.footer)

    def find_footer_and_visible(self):
        self.find_element(page_loc.footer)
        self.download_wait_by_visible(page_loc.footer)
        return True

    @allure.step('получаем текст "creative"')
    def get_text_creative(self):
        fact_word = self.get_text_by_element(page_loc.creative_word)
        return fact_word

    @allure.step('получаем текст "digital"')
    def get_text_digital(self):
        return self.get_text_by_element(page_loc.digital_word)

    @allure.step('получаем текст "production"')
    def get_text_production(self):
        return self.get_text_by_element(page_loc.production_word)

    @allure.step('получаем текст "© 2014 - 2025"')
    def get_text_2014(self):
        return self.get_text_by_element(page_loc.years)

    @allure.step('получаем текст "privacy policy"')
    def get_text_privacy_policy(self):
        self.download_wait_by_clickable(page_loc.privacy_policy)
        return self.get_text_by_element(page_loc.privacy_policy)
