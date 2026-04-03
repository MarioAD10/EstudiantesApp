import pytest
import os
import base64
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "http://localhost:5201"

@pytest.fixture(scope="function")
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--start-maximized")
    service = Service(ChromeDriverManager().install())
    d = webdriver.Chrome(service=service, options=options)
    d.implicitly_wait(5)
    yield d
    # Screenshot automático al final de cada prueba
    screenshot_dir = "screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{screenshot_dir}/{request.node.name}_{timestamp}.png"
    d.save_screenshot(path)
    d.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        screenshot_dir = "screenshots"
        screenshots = [
            f for f in os.listdir(screenshot_dir)
            if f.startswith(item.name) and f.endswith(".png")
        ] if os.path.exists(screenshot_dir) else []
        extras = []
        for s in sorted(screenshots):
            path = os.path.join(screenshot_dir, s)
            with open(path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
            extras.append({
                "name": s,
                "format": "image",
                "content": encoded,
                "mime_type": "image/png"
            })
        report.extras = extras