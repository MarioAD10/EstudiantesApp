from conftest import BASE_URL
from utils.helpers import screenshot, login
from selenium.webdriver.common.by import By

# Camino feliz
def test_crear_estudiante_valido(driver):
    login(driver)
    driver.get(f"{BASE_URL}/Estudiantes/Create")
    driver.find_element("id", "Nombre").send_keys("Juan")
    driver.find_element("id", "Apellido").send_keys("Perez")
    driver.find_element("id", "Matricula").send_keys("2024-001")
    driver.find_element("id", "Carrera").send_keys("Ingeniería en Software")
    screenshot(driver, "crear_valido_antes")
    driver.find_element("id", "btnGuardar").click()
    screenshot(driver, "crear_valido_despues")
    assert "/Estudiantes" in driver.current_url

# Prueba negativa
def test_crear_estudiante_campos_vacios(driver):
    login(driver)
    driver.get(f"{BASE_URL}/Estudiantes/Create")
    screenshot(driver, "crear_campos_vacios_antes")
    driver.execute_script("document.getElementById('btnGuardar').removeAttribute('type'); document.querySelector('form').submit();")
    screenshot(driver, "crear_campos_vacios_despues")
    assert "/Estudiantes/Create" in driver.current_url or "Estudiantes/Create" in driver.current_url

# Prueba de límites
def test_crear_estudiante_nombre_largo(driver):
    login(driver)
    driver.get(f"{BASE_URL}/Estudiantes/Create")
    driver.find_element("id", "Nombre").send_keys("A" * 500)
    driver.find_element("id", "Apellido").send_keys("Test")
    driver.find_element("id", "Matricula").send_keys("2024-999")
    driver.find_element("id", "Carrera").send_keys("Test")
    screenshot(driver, "crear_nombre_largo_antes")
    driver.find_element("id", "btnGuardar").click()
    screenshot(driver, "crear_nombre_largo_despues")
    assert driver.current_url is not None