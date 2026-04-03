from conftest import BASE_URL
from utils.helpers import screenshot, login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# Camino feliz
def test_listar_estudiantes(driver):
    login(driver)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    screenshot(driver, "listar_estudiantes")
    assert "table" in driver.page_source

# Prueba negativa — sin sesion debe redirigir al login
def test_listar_sin_sesion(driver):
    driver.get(f"{BASE_URL}/Estudiantes/Index")
    screenshot(driver, "listar_sin_sesion")
    # redirige al login, verificamos que no estamos en Estudiantes
    assert "Login" in driver.page_source or "/Account/Login" in driver.current_url

# Prueba de límites
def test_listar_tabla_visible(driver):
    login(driver)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    screenshot(driver, "listar_tabla_visible")
    assert "Lista de Estudiantes" in driver.page_source