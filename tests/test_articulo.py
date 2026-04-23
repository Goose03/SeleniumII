def test_bbc_article_page():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager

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

        article = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sc-ed3b7d3e-0.coERwv")))
        article.click()

        wait.until(lambda d: "bbc.com/news" in d.current_url and "/articles" in d.current_url or "/news/" in d.current_url)
        assert "bbc.com" in driver.current_url, "❌ Did not navigate to article page"

        title = wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        assert title.is_displayed(), "❌ Article title not visible"
        assert title.text.strip() != "", "❌ Article title is empty"

        paragraphs = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article p")))
        assert len(paragraphs) > 0, "❌ No article content found"

        visible_paragraphs = [p.text.strip() for p in paragraphs if p.text.strip() != ""]
        assert len(visible_paragraphs) > 0, "❌ Article paragraphs are empty"

        date_element = wait.until(EC.presence_of_element_located((By.TAG_NAME, "time")))
        assert date_element.is_displayed(), "❌ Publication date not visible"
        assert date_element.text.strip() != "", "❌ Publication date is empty"

    finally:
        driver.quit()