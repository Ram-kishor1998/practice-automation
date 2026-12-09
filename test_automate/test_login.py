import asyncio
from playwright.async_api import async_playwright, Page, expect
import pytest

@pytest.mark.asyncio
async def test_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless = False)
        page = await browser.new_page()
        await page.goto("https://www.saucedemo.com/")

        login = page.get_by_placeholder("Username")
        await login.fill("standard_user")
        # print("test 1")

        password = page.get_by_placeholder("Password")
        await password.fill("secret_sauce")
        # print("test 2")
        await expect(login).to_have_value("standard_user")
        await expect(password).to_have_value("secret_sauce")


        await page.get_by_role("button", name="Login").click()

        await page.wait_for_timeout(5000)

        # print("current URL". page.url)

        await expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html")
        await browser.close()
        


