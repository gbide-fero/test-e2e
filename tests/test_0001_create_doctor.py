import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from os import environ
import time
import subprocess
import json

chromium_path = environ['CHROMIUM_PATH']

options = webdriver.ChromeOptions()
options.add_argument('ignore-certificate-errors')
options.binary_location = chromium_path
# options.add_argument("--headless=new")

options.add_argument("--no-sandbox")

fe_url = environ['FE_URL'] if 'FE_URL' in environ else "http://localhost:8080"
api_url = environ['API_URL'] if 'API_URL' in environ else "http://localhost:3000"

# admin user email from env with fallback
admin_user_email = environ['ADMIN_USER_EMAIL'] if 'ADMIN_USER_EMAIL' in environ else "admin@quantuxtest.com"
admin_user_password = environ['ADMIN_USER_PASSWORD'] if 'ADMIN_USER_PASSWORD' in environ else "Password1"

def test_create_doctor_user():
  # Abrimos chrome
  browser = webdriver.Chrome(
    options=options
  )
  browser.accept_untrusted_certs = True
  browser.get(fe_url)
  
  try:
    first_name = "Doctor"
    last_name = "Test"
    # Iniciar sesión
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.ID, "email"))).send_keys(admin_user_email)
    browser.find_element(By.ID, "password").send_keys(admin_user_password)
    browser.find_element(By.XPATH, "//button[@type='submit']").click()

    # Navegar a la sección de Usuarios
    WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.XPATH, "//a/span[contains(text(), 'usuarios')]"))).click()

    # Iniciar la creación de un nuevo usuario
    WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.XPATH, "//a/span[contains(text(), 'Nuevo Usuario')]"))).click()

    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "firstName"))).send_keys(first_name)
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "lastName"))).send_keys(last_name)
    
    # Generar un email único para evitar conflictos en tests repetidos
    unique_email = f"doctor.test.{int(time.time())}@example.com"
    browser.find_element(By.NAME, "email").send_keys(unique_email)
        
    # Seleccionar el rol "Doctor"
    role_select = browser.find_element(By.NAME, "role-select")
    # El select es un input y no es clickeable para selenium
    #role_select.click()
    #WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//option[text()='Doctor']"))).click()

    # Cargar localidad
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "cityInput"))).send_keys("CABA")

    # Cargar DNI
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "governmentIdNumberInput"))).send_keys("12345678")

    # Desplegar combo Matrícula
    matricula_select = WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "matriculaSelect")))
    # Usamos JavaScript para hacer clic, ya que un clic normal puede no funcionar en inputs de selectores personalizados
    browser.execute_script("arguments[0].click();", matricula_select)

    # Seleccionar tipo de matricula
    matricula_option = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='Matrícula Nacional']"))
    )
    matricula_option.click()

    # Cargar numero de Matricula
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "licenseNumberInput"))).send_keys("MN 000000")

    # Cargar numero de entidad emisora de matricula
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "licenseEntityInput"))).send_keys("MSAL")

    # Desplegar combo Cuit/Cuil
    tax_id_type_select = WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "taxIdTypeSelect")))
    # Usamos JavaScript para hacer clic, ya que un clic normal puede no funcionar en inputs de selectores personalizados
    browser.execute_script("arguments[0].click();", tax_id_type_select)

    # Seleccionar tipo de cuit/cuil
    matricula_option = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='CUIL']"))
    )
    matricula_option.click()

    # Cargar numero de cuit/cuil
    WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.NAME, "taxIdNumberInput"))).send_keys("20123456789")

    # Enviar el formulario
    browser.find_element(By.XPATH, "//button[@type='submit']").click()

    # Verificar que el usuario fue creado via API
    
    # Imprimir todo el contenido de localStorage para depuración
    local_storage_string = browser.execute_script("return JSON.stringify(window.localStorage);")
    # print("LocalStorage content:", local_storage_string)
    local_storage_json = json.loads(local_storage_string)
    # print("LocalStorage content:", local_storage_json)
    # AJUSTA LA KEY DEL TOKEN SI ES DIFERENTE (p. ej. 'access_token', 'jwt')
    token = browser.execute_script("return window.localStorage.getItem('token');")
    # print("token content:", token)
    assert token is not None, "No se encontró el token en localStorage con la key 'token'."
    # Strip " chars to token
    token = token.replace('"', '')
    auth_header = f"Authorization: Bearer {token}"
    # print("Authorization header:", auth_header)
    # Construir y ejecutar el comando curl
    curl_command = [
        'curl',
        '-H', auth_header,
        f'{api_url}/users'
    ]
    
    result = subprocess.run(curl_command, capture_output=True, text=True, check=False)

    print("Curl stdout:", result.stdout)
    print("Curl stderr:", result.stderr)
    
    assert result.returncode == 0, f"Curl falló: {result.stderr}"
    assert result.stdout, "La respuesta de Curl está vacía."
    
    response_json = json.loads(result.stdout)
    
    # Buscar el usuario por email en la respuesta
    user_found = None
    for user in response_json.get('docs', []):
        if user.get('email') == unique_email:
            user_found = user
            break
    print("User found:", user_found)
    user_id = user_found.get('id') if user_found else 'N/A'
    print(f"User ID for email {unique_email}: {user_id}")
    user_curl_command = [
        'curl',
        '-H', auth_header,
        f'{api_url}/users/test/{user_id}'
    ]
    
    user_result = subprocess.run(user_curl_command, capture_output=True, text=True, check=False)

    print("Curl stdout:", user_result.stdout)
    print("Curl stderr:", user_result.stderr)

    user_result_json = json.loads(user_result.stdout)
    print("User details from API:", user_result_json)
    verification_token = user_result_json.get('verificationToken', 'N/A')
    print(f"Verification token for user {unique_email}: {verification_token}")
    password_reset_token = user_result_json.get('passwordResetToken', 'N/A')
    print(f"Password reset token for user {unique_email}: {password_reset_token}")
    user_verification_url = f"{fe_url}/invite/{verification_token}?passwordResetToken={password_reset_token}&email={unique_email}&name={first_name}%20{last_name}&role=doctor"
    browser.get(user_verification_url)
    # sleep a minute
    time.sleep(60)

    assert user_found is not None, f"No se encontró el usuario con email {unique_email} en la respuesta de la API."
  finally:
    # Cerrar el navegador
    browser.quit()

