import re

from playwright.sync_api import expect

from paylab_test.config import BASE_URL, USERS


def test_user_can_login(page):
    page.goto(f"{BASE_URL}/#/login")
    page.get_by_role("textbox", name="Username").fill("alice")
    page.get_by_role("textbox", name="Password").fill(USERS["alice"])
    page.get_by_role("button", name="Sign in").click()

    expect(page.get_by_role("button", name="Sign out")).to_be_visible()
    expect(page).to_have_url(re.compile(r"#/products"))
