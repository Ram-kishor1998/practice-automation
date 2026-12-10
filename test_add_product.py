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

        product1 = page.get_by_text("Sauce Labs Backpack")
        await product1.click()

        product_add = page.get_by_role("button", name="Add to cart")
        await product_add.click()

        await page.get_by_text("Back to products").click()

        await page.wait_for_timeout(3000)

        product2 = page.get_by_text("Sauce Labs Bike Light")
        await product2.click()

        product2_add = page.get_by_role("button", name="Add to cart")
        await product2_add.click()

        await page.wait_for_timeout(5000)

        add_cart = page.locator(".shopping_cart_link")
        await add_cart.click()

        await page.wait_for_timeout(3000)

        remove_product = page.locator('button[name="remove-sauce-labs-backpack"]')
        await remove_product.click()

        await page.wait_for_timeout(3000)

        cart_item = page.get_by_text("Sauce Labs Bike Light")
        await expect(cart_item).to_be_visible()

        await page.wait_for_timeout(3000)
        
       

        # cart_title = page.get_by_text("Your Cart")
        # await expect(cart_title).to_be_visible()
        # await page.wait_for_timeout(5000)
