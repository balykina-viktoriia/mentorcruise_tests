from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


class GooglePage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def open(self):
        self.driver.get("https://www.google.com")
        return self

    def accept_cookies(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='L2AGLb']")))
            btn.click()
        except Exception:
            pass
        return self

    def search(self, query: str):
        search_bar = self.wait.until(EC.element_to_be_clickable((By.NAME, "q")))
        search_bar.clear()
        search_bar.send_keys(query)
        search_bar.send_keys(Keys.RETURN)

        self.wait.until(EC.presence_of_element_located((By.ID, "search")))
        return self

    def open_mentorcruise_jason_result(self):
        link = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href, 'mentorcruise.com') and .//h3[contains(., 'Jason Zhang')]]"
                )
            )
        )
        link.click()
        self.wait.until(EC.url_contains("mentorcruise.com"))
        return self
