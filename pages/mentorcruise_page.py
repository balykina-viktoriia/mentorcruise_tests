from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class MentorCruisePage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def logo_is_visible(self) -> bool:
        # simple "try a few options" approach
        candidates = [
            (By.CSS_SELECTOR, "img[alt*='MentorCruise' i]"),
            (By.CSS_SELECTOR, "a[aria-label*='MentorCruise' i]"),
            (By.CSS_SELECTOR, "header a[href='/']"),
        ]

        for locator in candidates:
            try:
                el = self.wait.until(EC.visibility_of_element_located(locator))
                if el.is_displayed():
                    return True
            except Exception:
                continue

        return False
