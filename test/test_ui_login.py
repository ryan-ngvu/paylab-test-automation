import re

import pytest
from playwright.sync_api import expect

from paylab_test.config import BASE_URL, USERS


def test_user_can_login(page):
    page.goto(f"{BASE_URL}/#/login")
    page.get_by_role("textbox", name="Username").fill("alice")
    page.get_by_role("textbox", name="Password").fill(USERS["alice"])
    page.get_by_role("button", name="Sign in").click()

    expect(page.get_by_role("button", name="Sign out")).to_be_visible()
    expect(page).to_have_url(re.compile(r"#/products"))


def test_login_fails_with_wrong_password(page):
    page.goto(f"{BASE_URL}/#/login")
    page.get_by_role("textbox", name="Username").fill("alice")
    page.get_by_role("textbox", name="Password").fill("wrongpassword")
    page.get_by_role("button", name="Sign in").click()

    expect(page.get_by_text("Incorrect username or password")).to_be_visible()
    expect(page).to_have_url(re.compile(r"#/login"))
    expect(page.get_by_role("button", name="Sign in")).to_be_visible()


@pytest.mark.xfail(strict=True, reason="BUG: Sign out button visible when logged out")
def test_sign_out_hidden_when_logged_out(page):
    page.goto(f"{BASE_URL}/#/login")
    expect(page.get_by_role("button", name="Sign out")).not_to_be_visible()
