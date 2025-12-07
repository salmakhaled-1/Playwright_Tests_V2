from playwright.sync_api import expect

class TestVoting:
    def test_profile_save(self, logged_in_page):
        # Navigate to the car page
        popularmodelcard = logged_in_page.locator('img[src="/img/cars/Diablo.jpg"]')
        popularmodelcard.click()

        # Get number of votes before voting
        votes_locator = logged_in_page.locator("h4:has-text('Votes:') strong")
        before_votes = int(votes_locator.inner_text())

        # Add comment and vote
        logged_in_page.get_by_role("textbox", name="comment").fill("good car")
        logged_in_page.get_by_role("button", name="Vote!").click()

        # Check success message
        success_message = logged_in_page.get_by_text("Thank you for your vote!")
        expect(success_message).to_be_visible(timeout=10000)

        # Check votes increased
        after_votes = int(votes_locator.inner_text())
        assert after_votes == before_votes + 1, f"Expected {before_votes+1}, got {after_votes}"