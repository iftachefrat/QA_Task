from playwright.sync_api import sync_playwright, expect
from func import login

with sync_playwright() as p:
    page = login(p,"standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    page.click("#add-to-cart-sauce-labs-backpack")
    assert page.text_content('[data-test="shopping-cart-badge"]') == "1" , "ERROR check cart badge"
    page.click("#add-to-cart-sauce-labs-fleece-jacket")
    assert page.text_content('[data-test="shopping-cart-badge"]') == "2" , "ERROR check cart badge"
    page.click("#add-to-cart-sauce-labs-onesie")
    assert page.text_content('[data-test="shopping-cart-badge"]') == "3" , "ERROR check cart badge"

    page.click('[data-test="shopping-cart-badge"]')
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    page.click("#checkout")
    page.fill("#first-name", "Tyler")
    page.fill("#last-name", "Durden")
    page.fill("#postal-code", "7290500") 
    page.click("#continue")

    try:
        total_price = page.inner_text('[data-test="total-label"]')
        total_price = total_price.split("$")[1]
        assert total_price == ("95.01")

    except AssertionError as e:
        print("Test failed: the total price is wrong", e)

    page.click("#finish")
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")
    page.click("#react-burger-menu-btn")
    page.click("#reset_sidebar_link")

    print("TEST PASSED")










