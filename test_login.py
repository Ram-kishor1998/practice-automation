import asyncio
from playwright.async_api import async_playwright, Page, expect
import pytest

@pytest.mark.asyncio
async def test_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://testautomationpractice.blogspot.com/")

        name=page.get_by_role("textbox", name="Enter Name")
        await name.fill("Ram")

        email=page.get_by_role("textbox", name="Email")
        await email.fill("example@gmail.com")

        phone=page.get_by_role("textbox", name="Phone")
        await phone.fill("9876543210")

        address=page.get_by_label("Address")
        await address.fill("i am from haryana")
    
        await page.wait_for_timeout(3000) 


        await expect(name).to_have_value("Ram")
        await expect(phone).to_have_value("9876543210")
        await expect(address).to_have_value("i am from haryana")

        await browser.close()

        # await page.get_by_role("textbox", name="Enter Name").fill("Ram")
        # await page.get_by_role("textbox", name="Email").fill("example@gmail.com")
        # await page.get_by_role("textbox", name="Phone").fill("9876543210")

        # await page.get_by_label("Address").fill("i am from haryana")

        # await page.wait_for_timeout(3000)

        # await expect(page.get_by_role("textbox", name="Enter Name")).to_have_value("Ram")
        # await expect(page.get_by_role("textbox", name="Email")).to_have_value("example@gmail.com")
        # await expect(page.get_by_role("textbox", name="Phone")).to_have_value("9876543210")
        # await expect(page.get_by_label("Address")).to_have_value("i am from haryana")



        




