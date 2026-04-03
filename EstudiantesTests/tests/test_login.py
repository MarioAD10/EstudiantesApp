from conftest import BASE_URL
from utils.helpers import screenshot, login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# Camino feliz
def test_login_exitoso(driver):
    login(driver)
    screenshot(driver, "login_exitoso")
    assert "/Estudiantes" in driver.current_url

# Prueba negativa
def test_login_password_incorrecta(driver):
    login(driver, password="wrongpass", esperar_redireccion=False)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "btnLogin"))
    )
    screenshot(driver, "login_password_incorrecta")
    assert "/Account/Login" in driver.current_url

# Prueba de límites
def test_login_campos_vacios(driver):
    driver.get(f"{BASE_URL}/Account/Login")
    driver.find_element(By.ID, "btnLogin").click()
    screenshot(driver, "login_campos_vacios")
    assert "/Account/Login" in driver.current_url