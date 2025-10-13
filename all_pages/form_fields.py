from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
from selenium.webdriver.common.action_chains import ActionChains
import allure



class FormFields:
    URL = "https://practice-automation.com/form-fields/"

    def __init__(self, driver, timeout=5):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
       

# Локаторы:
    name = (By.ID, "name-input")
    password = (By.CSS_SELECTOR, 'input[type="password"]')
    #для значений чекбоксов What is your favorite drink?
    def checkbox_by_value(self, drink_name):
        return (By.XPATH, f"//input[@type='checkbox' and @value='{drink_name}']")
    #для значения radio-кнопки для What is your favorite color?
    def radiobtn_by_value(self, color):
        return (By.XPATH, f"//input[@type='radio' and @value='{color}']")
    like_automation = (By.ID, "automation")
    email = (By.ID, "email")
    message = (By.ID, "message")
    tools = (By.CSS_SELECTOR, "label + ul li")
    submit = (By.ID, "submit-btn")


    def open_URL(self):
        self.driver.get(self.URL)
        return self
 
 #Действия для шагов:
    def scrol_and_click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        element.click()
        
    def scrol_and_send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        element.clear()
        element.send_keys(text)
        
    #Выбираем случайный вариант из списка (даже пустой)
    def scrol_and_select(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        select = Select(element)
        options = select.options
        random_choice = random.choice(options)
        select.select_by_visible_text(random_choice.text)
        with allure.step(f"Выбран: {random_choice.text}"):
            pass
        return self

 #Шаги:    
    @allure.step("Вводим имя:{your_name}")
    def enter_name(self, your_name):
        self.scrol_and_send_keys(self.name, your_name)
        return self
    
    @allure.step("Вводим пароль:{your_password}")
    def enter_password(self, your_password):
        self.scrol_and_send_keys(self.password, your_password)
        return self

    #Выбираем чекбоксы What is your favorite drink?
    @allure.step("Выбор напитков (чекбоксы):{drinks}")
    def select_drinks(self, *drinks):
        for drink in drinks:
            self.scrol_and_click(self.checkbox_by_value(drink))
        return self
    
    #Выбираем What is your favorite color?
    @allure.step("Выбор цвета (радиокнопка): {color}")
    def select_color(self, color):
        self.scrol_and_click(self.radiobtn_by_value(color))
        return self
    
    @allure.step("Нравится ввтоматизация? (выбор случайного из выпадающего списка)")
    def select_random_option(self):
        self.scrol_and_select(self.like_automation)
        return self
        
    @allure.step("Ввод эмейла: {your_email}")
    def enter_email(self, your_email):
        self.scrol_and_send_keys(self.email, your_email)
        return self

    @allure.step("Заполнение сообщения")
    def enter_message_from_tools(self):
        # Находим список инструментов и считаем их
        tools_elements = self.wait.until(EC.visibility_of_all_elements_located(self.tools))
        tools = [tool.text for tool in tools_elements]
        count = len(tools)
        longest_tool = max(tools, key=len)
        my_message = f"Всего Automation tools: {count}. Больше всего символов: {longest_tool}"
        self.scrol_and_send_keys(self.message, my_message)
        with allure.step(f"Записано: {my_message}"):
            pass
        return self
    
    @allure.step("Нажимаем Submit")
    # Т.к. мои действия с прокруткой в центр, а кнопку в центр не прокрутить, то для нее отдельное нажатие
    # Кнопка не нажималась обычным способом из-за того, что у нее есть изменение отображения при наведении, 
    # поэтому сначала наводим, потом кликаем
    def click_submit(self):
       element = self.wait.until(EC.element_to_be_clickable(self.submit))
       actions = ActionChains(self.driver)
       # Создаем очередь действий:
        # Наводим курсор
       actions.move_to_element(element)
        # Кликаем
       actions.click(element)
       # Выполняем действия
       actions.perform()
       return self
        
    def get_alert_text(self):
        alert = self.wait.until(EC.alert_is_present())
        return alert.text
