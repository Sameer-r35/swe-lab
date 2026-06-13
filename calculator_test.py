from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testsheepnz.github.io/BasicCalculator.html")

time.sleep(2)

def calculate(first, second, operation, integer_only=False):

    # enter first number
    driver.find_element(By.ID, "number1Field").clear()
    driver.find_element(By.ID, "number1Field").send_keys(str(first))

    # enter second number
    driver.find_element(By.ID, "number2Field").clear()
    driver.find_element(By.ID, "number2Field").send_keys(str(second))

    # select operation
    op_dropdown = Select(driver.find_element(By.ID, "selectOperationDropdown"))
    op_dropdown.select_by_visible_text(operation)

    # integer toggle
    int_checkbox = driver.find_element(By.ID, "integerSelect")
    if integer_only != int_checkbox.is_selected():
        int_checkbox.click()

    # click calculate
    driver.find_element(By.ID, "calculateButton").click()

    time.sleep(1)

    # get result
    result = driver.find_element(By.ID, "numberAnswerField").get_attribute("value")
    print(f"{first} {operation} {second} = {result}")

    return result



# Test case

calculate(5, 4, "Multiply")

calculate(10, 5, "Add")

calculate(20, 8, "Subtract")

calculate(10, 2, "Divide")

calculate(5, 3, "Concatenate")

calculate(5, 2, "Divide", integer_only=True)
