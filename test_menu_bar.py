from playwright.async_api import Page, expect, async_playwright
import pytest
import asyncio

@pytest.mark.asyncio

async def test_menu_bar():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.saucedemo.com/")

        login=page.get_by_placeholder("Username")
        await login.fill("standard_user")

        password=page.get_by_placeholder("Password")
        await password.fill("secret_sauce")

        await page.get_by_role("button", name="Login").click()

        await page.wait_for_timeout(3000)

        open_menu = page.get_by_role("button", name="Open Menu")
        await open_menu.click()

        await page.wait_for_timeout(5000)

        logout = page.get_by_role("button", name="Logout")
        await logout.click()

        login_page = page.locator("//div[@role='main']")
        await expect(login_page).to_be_visible()


        await page.wait_for_timeout(3000)


        

