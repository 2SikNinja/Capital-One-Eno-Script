from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically manages chromedriver
s = Service(ChromeDriverManager().install())

options = Options()
options.add_experimental_option(
    "excludeSwitches", ["enable-logging", "enable-automation"]
)

driver = webdriver.Chrome(service=s, options=options)
driver.get("https://myaccounts.capitalone.com/VirtualCards/Manager")
input("Log in and press Enter when ready...")

while True:
    try:
        # Click first card in the list
        driver.find_element(
            "css selector",
            "#c1-ease-table-row-975 > c1-ease-cell.c1-ease-table__cell.cdk-cell.manage-token-cell.cdk-column-manageToken.c1-ease-column-manageToken.ng-star-inserted > c1-ease-commerce-virtual-cards-table-manage-icon > button > gng-icon.c1-ease-commerce-virtual-cards-manager__manage-token-icon-web.gng-icon__color-blue-55.gng-icon--medium-size > svg",
        ).click()
        time.sleep(3)

        # Click delete button (tertiary danger button)
        driver.find_element(
            "css selector",
            "#c1-ease-dialog-26 > div > c1-ease-commerce-manage-virtual-card-dialog > c1-ease-dialog > div.c1-ease-dialog-content__wrapper > c1-ease-dialog-content > c1-ease-commerce-manage-virtual-card-workflow > c1-ease-commerce-manage-virtual-card-edit > div > c1-ease-commerce-manage-virtual-card-edit-form-bound > form > button.c1-ease-commerce-manage-virtual-card-edit-form__button.grv-button--size-medium.grv-button-tertiary--danger.grv-button--full-width.grv-button.ng-star-inserted",
        ).click()
        time.sleep(2)

        # Click confirm delete button (primary danger button)
        driver.find_element("css selector", "button.grv-button-primary--danger").click()
        time.sleep(3)

        # Close the dialog instead of reloading
        driver.find_element("css selector", "c1-ease-dialog > button").click()
        time.sleep(2)

        print("Card deleted successfully")
    except Exception as e:
        print(f"Error or no more cards: {e}")
        break

    time.sleep(1)

print("All cards deleted!")
driver.quit()
