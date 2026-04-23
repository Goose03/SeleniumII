def test_bbc_search_functionality():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.common.keys import Keys
    import time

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
        time.sleep(1)
        search_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
        assert search_input.is_displayed(), "❌ Search input not visible"

        keyword = "climate change"
        search_input.send_keys(keyword)
        search_input.send_keys(Keys.ENTER)

        results = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article h2, h2")))
        assert len(results) > 0, "❌ No results found for valid search"

        matches = [r.text.lower() for r in results if keyword.lower() in r.text.lower()]
        assert len(matches) > 0, f"❌ No results contain keyword '{keyword}'"


        driver.get("https://www.bbc.com/news")

        search_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".sc-643c51a4-3.dcFqSm")))
        search_button.click()

        search_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
        time.sleep(1)
        fake_keyword = "asdlkfjasldkfjalskdfj"
        search_input.send_keys(fake_keyword)
        search_input.send_keys(Keys.ENTER)

        no_results_msg = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Sorry there are no results')]")))
        assert no_results_msg.is_displayed(), "❌ No-results message not visible"

    finally:
        driver.quit()