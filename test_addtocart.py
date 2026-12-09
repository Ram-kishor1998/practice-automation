import pytest
from playwright.async_api import async_playwright, Page, expect
import asyncio

@pytest.mark.asyncio

async def test_addtocart():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.saucedemo.com/")

        login = page.get_by_placeholder("Username")
        await login.fill("standard_user")

        password = page.get_by_placeholder("Password")
        await password.fill("secret_sauce")

        await page.get_by_role("button", name="Login").click()

        add_cart = page.get_by_role("button", name="Cart, empty")
        await add_cart.click()

        cart_title = page.get_by_text("Your Cart")
        await expect(cart_title).to_be_visible()

        await page.wait_for_timeout(5000)

        await browser.close()



