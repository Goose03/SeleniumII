def test_bbc_search_functionality():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.common.keys import Keys


    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://www.bbc.com/news")

        search_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".sc-643c51a4-3.dcFqSm")))
        search_button.click()

        search_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='level0NavButton-/sport']")))
        search_button.click()

        wait.until(lambda d: "/sport" in d.current_url)
        assert "/sport" in driver.current_url, "❌ Did not navigate to Sport section"

    finally:
        driver.quit()