from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class MentorCruisePage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def logo_is_visible(self) -> bool:
        try:
            logo = self.wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "img[alt*='MentorCruise']")
                )
            )
            return logo.is_displayed()
        except Exception:
            return False
