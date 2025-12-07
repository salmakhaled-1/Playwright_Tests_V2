from playwright.sync_api import expect

class TestProfile:
    def test_change_password_success(self, logged_in_page):
        logged_in_page.get_by_role("link", name="Profile").click()
        logged_in_page.get_by_label('Current Password').fill("Salma@122")
        logged_in_page.get_by_label('New Pasword').fill("Salma@123")
        logged_in_page.get_by_label('Confirm Password').fill("Salma@123")
        logged_in_page.get_by_role("combobox", name="language").select_option("English")
        logged_in_page.get_by_role("button", name="Save").click()
  
  
        success_message = logged_in_page.locator("div.result.alert.alert-success").first
        expect(success_message).to_have_text("The profile has been saved successful", timeout=10000)
        
    def test_change_password_mismatch(self, logged_in_page):
        logged_in_page.get_by_role("link", name="Profile").click()
        logged_in_page.get_by_label('Current Password').fill("Salma@123")
        logged_in_page.get_by_label('New Pasword').fill("Salmaa@123")
        logged_in_page.get_by_label('Confirm Password').fill("Salmma@123")
        logged_in_page.get_by_role("combobox", name="language").select_option("English")
        
        error_message = logged_in_page.get_by_text("Passwords do not match")
        expect(error_message).to_be_visible()

        logged_in_page.get_by_role("combobox", name="language").select_option("English")
        
        save_button = logged_in_page.get_by_role("button", name="Save")
        expect(save_button).to_be_disabled()

  
  
        