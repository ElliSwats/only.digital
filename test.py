import allure
from pages.main_page import MainPage
from data import (creative_word_text, digital_word_text, production_word_text, years_text, privacy_policy_text)


class TestFooterElement:

    @allure.title('тест успешная проверка наличия footer и элементов "creative, digital, '
                  'production, © 2014 - 2025, privacy policy" в footer')
    def test_check_footer_and_text_in_footer(self, driver):
        main_page = MainPage(driver)
        main_page.accept_page_cookie_scroll_to_end_page()
        fact_word_creative = main_page.get_text_creative()
        fact_word_digital = main_page.get_text_digital()
        fact_word_production = main_page.get_text_production()
        fact_word_years = main_page.get_text_2014()
        fact_words_privacy_policy = main_page.get_text_privacy_policy()
        footer = main_page.find_footer_and_visible()

        with allure.step('Проверяем присутствие footer'):
            assert footer is True
        with allure.step('Проверяем присутствие элементов creative, digital, production, © 2014 - 2025, privacy policy'
                         ' в footer через получение текста элементов'):
            assert fact_word_creative == creative_word_text
            assert fact_word_digital == digital_word_text
            assert fact_word_production == production_word_text
            assert fact_word_years == years_text
            assert fact_words_privacy_policy == privacy_policy_text
