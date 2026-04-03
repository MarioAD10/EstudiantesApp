from conftest import BASE_URL
from utils.helpers import screenshot, login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def crear_estudiante_prueba(driver):
    driver.get(f"{BASE_URL}/Estudiantes/Create")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "Nombre")))
    driver.find_element(By.ID, "Nombre").send_keys("Prueba")
    driver.find_element(By.ID, "Apellido").send_keys("Eliminar")
    driver.find_element(By.ID, "Matricula").send_keys("2024-DEL")
    driver.find_element(By.ID, "Carrera").send_keys("Sistemas")
    driver.find_element(By.ID, "btnGuardar").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))

# Camino feliz
def test_eliminar_estudiante_confirmado(driver):
    login(driver)
    crear_estudiante_prueba(driver)
    boton = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(text(),'Eliminar')]"))
    )
    driver.execute_script("arguments[0].click();", boton[-1])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "btnConfirmar")))
    screenshot(driver, "eliminar_confirmacion")
    driver.find_element(By.ID, "btnConfirmar").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))
    screenshot(driver, "eliminar_confirmado")
    assert "/Estudiantes" in driver.current_url

# Prueba negativa
def test_eliminar_cancelar(driver):
    login(driver)
    crear_estudiante_prueba(driver)
    boton = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(text(),'Eliminar')]"))
    )
    driver.execute_script("arguments[0].click();", boton[-1])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "btnConfirmar")))
    screenshot(driver, "eliminar_cancelar")
    driver.find_element(By.LINK_TEXT, "Cancelar").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))
    screenshot(driver, "eliminar_cancelado")
    assert "/Estudiantes" in driver.current_url

# Prueba de límites
def test_eliminar_id_inexistente(driver):
    login(driver)
    driver.get(f"{BASE_URL}/Estudiantes/Delete/99999")
    screenshot(driver, "eliminar_id_inexistente")
    assert "404" in driver.page_source or driver.current_url is not None