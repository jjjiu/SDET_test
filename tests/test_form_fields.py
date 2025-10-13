#Импорты для Allure:
import sys
from pathlib import Path
# Добавляем корень проекта в sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))
import allure


import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from all_pages.form_fields import FormFields



@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # запуск браузера в фоновом режиме
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()

@allure.title("Проверка заполнения полей и отправки формы")
@allure.description("Этот тест проверяет возможность взаимодействия с полями формы и отправку этой формы")
def test_form_fill_and_submit(driver):
    form = FormFields(driver).open_URL().enter_name("Test User").enter_password("Qwerty123*/").select_drinks("Milk", "Coffee").select_color("Yellow").select_random_option().enter_email("name@example.com").enter_message_from_tools().click_submit()

    # Получаем текст алерта
    with allure.step("Получаем текст алерта"):
        alert_text = form.get_alert_text()

    # Проверка
    assert alert_text == "Message received!"