import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Скролл до конца страницы')
    def scroll(self):
        self.driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')

    @allure.step('Найти элемент')
    def find_element(self, locator):
        self.driver.find_element(*locator)

    @allure.step('Кликнуть на элемент')
    def click_by_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Ожидание видимости элемента')
    def download_wait_by_visible(self, locator):
        return WebDriverWait(self.driver, 15).until(ec.visibility_of_element_located(locator))

    @allure.step('Ожидание кликабельности элемента')
    def download_wait_by_clickable(self, locator):
        return WebDriverWait(self.driver, 15).until(ec.element_to_be_clickable(locator))

    @allure.step('Получить текст элемента')
    def get_text_by_element(self, locator):
        self.download_wait_by_visible(locator)
        element = self.driver.find_element(*locator)
        return element.text

    @allure.step('принимаем куки')
    def accept_cookie(self, locator):
        self.click_by_element(locator)

    @allure.step('Элемент больше не находится в видимости')
    def invisible_element(self, locator):
        return WebDriverWait(self.driver, 15).until(ec.invisibility_of_element_located(locator))
