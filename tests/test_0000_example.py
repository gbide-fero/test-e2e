import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from os import environ

options = webdriver.ChromeOptions()
options.add_argument('ignore-certificate-errors')
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
# Required for running as root in a container
options.add_argument("--disable-dev-shm-usage")

fe_url = environ['FE_URL'] if 'FE_URL' in environ else "http://localhost:8080"

def test_example():
  # Debug FE url
  print(f"FE_URL: {fe_url}")
  # Abrimos chrome
  browser = webdriver.Chrome(
    options=options
  )
  browser.accept_untrusted_certs = True
  browser.get(fe_url)
  
  try:
    # Wait for the title to be present
    WebDriverWait(browser, 10).until(EC.title_is("Consultorio Quantux Salud"))
    
    # Assert the title of the page
    assert "Consultorio Quantux Salud" in browser.title
      
  finally:
    # Close the browser
    browser.quit()

