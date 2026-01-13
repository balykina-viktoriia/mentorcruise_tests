from pages.google_page import GooglePage
from pages.mentorcruise_page import MentorCruisePage


def test_logo_present(driver, wait):
    GooglePage(driver, wait)\
        .open()\
        .accept_cookies()\
        .search("Mentorcruise Jason Zhang")\
        .open_mentorcruise_jason_result()

    assert MentorCruisePage(driver, wait).logo_is_visible(), "Logo not found"
