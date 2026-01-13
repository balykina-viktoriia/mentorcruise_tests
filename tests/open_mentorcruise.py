from pages.google_page import GooglePage

def open_mentorcruise(driver, wait):
    GooglePage(driver, wait)\
        .open()\
        .accept_cookies()\
        .search("Mentorcruise Jason Zhang")\
        .open_mentorcruise_jason_result()

    assert "mentorcruise.com" in driver.current_url.lower()

