import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from os import environ

chromium_path = environ['CHROMIUM_PATH']

options = webdriver.ChromeOptions()
options.add_argument('ignore-certificate-errors')
options.binary_location = chromium_path
options.add_argument("--headless=new")

options.add_argument("--no-sandbox")

def test_example():
  # Abrimos chrome
  browser = webdriver.Chrome(
    options=options
  )
  browser.accept_untrusted_certs = True
  browser.get("http://localhost:8080")
  
  try:
    # Wait for the title to be present
    WebDriverWait(browser, 10).until(EC.title_is("Consultorio Quantux Salud"))
    
    # Assert the title of the page
    assert "Consultorio Quantux Salud" in browser.title
      
  finally:
    # Close the browser
    browser.quit()

