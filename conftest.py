from playwright.sync_api import expect, sync_playwright
import pytest
import time

@pytest.fixture(scope="session")
def pages():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Navigate to the web page
        page.goto("https://demoqa.com/", wait_until="load")

        # Navigate to Book Store Application
        page.get_by_text("Book Store Application").click()
        page.wait_for_timeout(5000)

        # navigate to login page
        page.locator('//div[@id="root"]//span[@class="text" and text() ="Login"]').click()
        page.wait_for_timeout(5000)

        # navigate to login page and fill the username and password
        page.locator('//input[@id="userName"]').fill("lokanath0d")
        page.locator('//input[@id="password"]').fill("Lokanath@7874")

        page.locator('#login').click()

        page.wait_for_timeout(5000)
        
        yield page
        browser.close()
