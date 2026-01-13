from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from tests.open_mentorcruise import open_mentorcruise
from tests.mentorcruise_logo_present import mentorcruise_logo_present


def run(test_fn):
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        test_fn(driver, wait)
        print(f"{test_fn.__name__}: PASSED")
    except AssertionError as e:
        print(f"{test_fn.__name__}: FAILED - {e}")
    except Exception as e:
        print(f"{test_fn.__name__}: ERROR - {type(e).__name__}: {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    run(open_mentorcruise)
    run(mentorcruise_logo_present)
