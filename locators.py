from selenium.webdriver.common.by import By
from dataclasses import dataclass


@dataclass
class Locators:

    # локатор кнопки "okay" куки
    coockie_button = [By.XPATH, "//div[@class='Cookie_rootBottom__nPcqz']//button"]
    # локатор футера
    footer = [By.XPATH, "//footer[contains(@class, 'Footer')]"]
    # локатор creative
    creative_word = [By.XPATH, "//span[@class='word' and text()='creative']"]
    # Локатор digital
    digital_word = [By.XPATH, "//span[@class='word' and text()='digital']"]
    # Локатор production
    production_word = [By.XPATH, "//span[@class='word' and text()='production']"]
    # Локатор года 2014-2025
    years = [By.XPATH, "//p[@class='h4 Footer_year__nyNCc']"]
    # Политика конфиденциальности
    privacy_policy = [By.XPATH, "//a[@class='text2 Footer_privacy__NdtU9']"]
