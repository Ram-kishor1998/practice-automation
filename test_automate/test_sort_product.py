import pytest
from playwright.async_api import async_playwright, Page, expect
import asyncio

@pytest.mark.asyncio
async def test_sort_product():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto("https://www.saucedemo.com/")
        login = page.get_by_placeholder("Username")
        await login.fill("standard_user")

        password = page.get_by_placeholder("Password")
        await password.fill("secret_sauce")

        await page.get_by_role("button", name="Login").click()

        await page.wait_for_timeout(3000)

        sort_dropdown = page.get_by_role("combobox", name="Sort products")
        await sort_dropdown.select_option("lohi")

        await page.wait_for_timeout(5000)

        await expect(sort_dropdown).to_have_value("lohi")

        await browser.close()



