from playwright.sync_api import expect

class TestRegister:
    def test_register_user(self, page):
        page.goto("https://buggy.justtestit.org/")
        page.get_by_role("link", name="Register").click()
        page.locator("#username").fill("hsalma")
        page.locator("#firstName").fill("jana")
        page.locator("#lastName").fill("ahmed")
        page.locator("#password").fill("S@lma127")
        page.locator("#confirmPassword").fill("S@lma127")
        page.locator("button.btn.btn-default[type='submit']").click()
        
        
        expect(page.get_by_text("Registration is successful")).to_be_visible()