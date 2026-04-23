def test_bbc_news_page():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    try:
        driver.get("https://www.bbc.com/news")

        wait = WebDriverWait(driver, 10)

        wait.until(EC.title_contains("BBC News"))
        assert "BBC News" in driver.title

        header = wait.until(EC.presence_of_element_located((By.TAG_NAME, "header")))
        assert header.is_displayed()

        footer = wait.until(EC.presence_of_element_located((By.TAG_NAME, "footer")))
        assert footer.is_displayed()

        # El selector se ve feo pero es el unico que tiene el boton de busqueda y si es persistente
        search = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sc-643c51a4-3.dcFqSm")))
        assert search.is_displayed()

        articles = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h2")))
        assert len(articles) > 0

    finally:
        driver.quit()