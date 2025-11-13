from playwright.sync_api import sync_playwright, expect
from func import login

with sync_playwright() as p:
    page = login(p,"locked_out_user","secret_sauce")
    try:
        expect(page.locator('[data-test="error"]')).to_be_visible(timeout=2500)
        error_text = page.inner_text('[data-test="error"]')
        error_text=="Epic sadface: Sorry, this user has been locked out."
        print("TEST PASSED - user has been locked out")

    except AssertionError as e:
         print("TEST FAIELD - Login succeeded for unauthorized user")



    
   




    