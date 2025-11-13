from playwright.sync_api import sync_playwright, expect
from test_checkout import checkout
from func import login
import time

with sync_playwright() as p:
    page=login(p,"problem_user","secret_sauce")
    badge = page.locator('[data-test="shopping-cart-badge"]')

    if(badge.count() > 0):
            page.click('[data-test="shopping-cart-badge"]')    
            for button in page.locator(".btn btn_secondary btn_small cart_button").all():
                page.screenshot(path=f"screenshot_{int(time.time())}.png")
                button.click()

            page.click("#continue-shopping")
    
    try:
        expect(page.locator('[data-test="shopping-cart-badge"]')).not_to_be_visible()
    except AssertionError as e:
        page.screenshot(path=f"screenshot_{int(time.time())}.png")
        print("ERROR - TEST FAIELD")


    count = 0
    page.click("#add-to-cart-sauce-labs-backpack")
    try:
        assert int(page.text_content('[data-test="shopping-cart-badge"]')) == count+1, "ITEM IS NOT ADDING TO THE CART"
        count+=1
    except AssertionError as e:
        page.screenshot(path=f"screenshot_{int(time.time())}.png")
        print("ERROR - TEST FAIELD ITEM IS NOT IN CART")

         
    page.click("#add-to-cart-sauce-labs-fleece-jacket")
    try:
        assert int(page.text_content('[data-test="shopping-cart-badge"]')) == count+1, "ITEM IS NOT ADDING TO THE CART"
        count+=1
    except AssertionError as e:
        page.screenshot(path=f"screenshot_{int(time.time())}.png")
        print("ERROR - TEST FAIELD ITEM 'FLEECE' IS NOT IN CART")
   
    page.click("#add-to-cart-sauce-labs-onesie")
    try:
        assert int(page.text_content('[data-test="shopping-cart-badge"]')) == count+1, "ITEM IS NOT ADDING TO THE CART"
        count+=1
    except AssertionError as e:
        page.screenshot(path=f"screenshot_{int(time.time())}.png")
        print("ERROR - TEST FIELD ITEM IS NOT IN CART")
        
    try:
        checkout(page,"Tyler","Durden","7290500")
    except AssertionError as e:
        page.screenshot(path=f"screenshot_{int(time.time())}.png")
        print(f"ERROR {e} - TEST FIELD")






        

    




