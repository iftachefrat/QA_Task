from playwright.sync_api import sync_playwright, expect

def checkout(page, first_name, last_name, zip_code):
        
        page.click('[data-test="shopping-cart-badge"]')
        expect(page).to_have_url("https://www.saucedemo.com/cart.html")
        page.click("#checkout")
        expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
        page.fill("#first-name", first_name)
        page.fill("#last-name", last_name)
        page.fill("#postal-code", zip_code) 
        page.click("#continue")
        expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
        page.click("#finish")
        expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
        expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")

