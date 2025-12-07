from playwright.sync_api import expect

class TestProfile:
    def test_profile_save(self, logged_in_page):
        logged_in_page.get_by_role("link", name="Profile").click()
        logged_in_page.locator('[name="age"]').fill("25")
        logged_in_page.locator('#hobby').select_option("Reading")
        logged_in_page.get_by_role("button", name="Save").click()

        success_message = logged_in_page.locator("div.result.alert.alert-success").first
        expect(success_message).to_have_text("The profile has been saved successful", timeout=10000)