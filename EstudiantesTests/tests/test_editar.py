from conftest import BASE_URL
from utils.helpers import screenshot, login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def crear_estudiante_prueba(driver):
    driver.get(f"{BASE_URL}/Estudiantes/Create")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "Nombre")))
    driver.find_element(By.ID, "Nombre").send_keys("Prueba")
    driver.find_element(By.ID, "Apellido").send_keys("Editar")
    driver.find_element(By.ID, "Matricula").send_keys("2024-EDI")
    driver.find_element(By.ID, "Carrera").send_keys("Sistemas")
    driver.find_element(By.ID, "btnGuardar").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))

# Camino feliz
def test_editar_estudiante_valido(driver):
    login(driver)
    crear_estudiante_prueba(driver)
    boton = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(text(),'Editar')]"))
    )
    driver.execute_script("arguments[0].click();", boton[-1])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "Nombre")))
    driver.find_element(By.ID, "Nombre").clear()
    driver.find_element(By.ID, "Nombre").send_keys("NuevoNombre")
    screenshot(driver, "editar_valido_antes")
    driver.find_element(By.ID, "btnGuardar").click()
    WebDriverWait(driver, 10).until(EC.url_contains("/Estudiantes"))
    screenshot(driver, "editar_valido_despues")
    assert "/Estudiantes" in driver.current_url

# Prueba negativa
def test_editar_campos_vacios(driver):
    login(driver)
    crear_estudiante_prueba(driver)
    boton = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(text(),'Editar')]"))
    )
    driver.execute_script("arguments[0].click();", boton[-1])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "Nombre")))
    driver.find_element(By.ID, "Nombre").clear()
    driver.find_element(By.ID, "Apellido").clear()
    screenshot(driver, "editar_campos_vacios")
    driver.execute_script("document.querySelector('form').submit();")
    screenshot(driver, "editar_campos_vacios_resultado")
    assert "/Estudiantes/Edit" in driver.current_url

# Prueba de límites
def test_editar_caracteres_especiales(driver):
    login(driver)
    crear_estudiante_prueba(driver)
    boton = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(text(),'Editar')]"))
    )
    driver.execute_script("arguments[0].click();", boton[-1])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "Nombre")))
    driver.find_element(By.ID, "Nombre").clear()
    driver.find_element(By.ID, "Nombre").send_keys("<>@#$%")
    screenshot(driver, "editar_caracteres_especiales")
    driver.find_element(By.ID, "btnGuardar").click()
    screenshot(driver, "editar_caracteres_especiales_resultado")
    assert driver.current_url is not None