from random_weight import assign_weights_and_select, weights_map, multi_select_questions
from get_html import survey

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random


LIMIT = 40

FORM_URL = "https://forms.gle/WrqjhXN6rdQdf7gCA"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--headless")
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)
driver.get(FORM_URL)

def click_option_for_question(question_text, answer_text):

    question_xpath = (
        f'//div[@role="listitem" and '
        f'.//span[normalize-space()="{question_text}"]]'
    )

    question_block = wait.until(
        EC.presence_of_element_located((By.XPATH, question_xpath))
    )

    try:
        option = question_block.find_element(
            By.XPATH,
            f'.//span[normalize-space()="{answer_text}"]'
        )
    except:
        option = question_block.find_element(
            By.XPATH,
            f'.//*[@role="radio" and @aria-label="{answer_text}"]'
        )

    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        option
    )
    driver.execute_script("arguments[0].click();", option)

    time.sleep(0.4)

def submit_form():
    submit_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Submit']")
    ))
    driver.execute_script("arguments[0].click();", submit_btn)


for _ in range(LIMIT):

    responses = assign_weights_and_select(
        survey,
        weights_map,
        multi_select_questions
    )

    for question, answer in responses.items():

        if isinstance(answer, list):  # multi-select
            for opt in answer:
                click_option_for_question(question, opt)
        else:
            click_option_for_question(question, answer)

    submit_form()

    time.sleep(random.uniform(1.5, 3))

    another = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[contains(text(),'Submit another response')]")
    ))
    another.click()

    time.sleep(random.uniform(2, 4))  