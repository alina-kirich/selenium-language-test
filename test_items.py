import time
from selenium.webdriver.common.by import By

def test_guest_can_add_product_to_basket(browser):
    browser.get(
        "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    )
    time.sleep(30)
    
    button = browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")

    assert button.is_displayed(), "Add to basket button is not displayed"
    
    