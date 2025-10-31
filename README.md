# Test Automation Framework - Avianca

Framework de automatización para pruebas del sitio web de Avianca usando Selenium WebDriver con Python.

## Características

- ✅ Patrón Page Object Model (POM)
- ✅ Soporte para Chrome y Firefox
- ✅ Ejecución en paralelo con pytest-xdist
- ✅ Reportes Allure detallados
- ✅ Base de datos SQLite para resultados
- ✅ Logging comprehensivo
- ✅ Captura de screenshots y videos
- ✅ 7 casos de prueba automatizados

## Requisitos Previos

### Windows
1. Python 3.8+ [Descargar](https://www.python.org/downloads/)
2. Git [Descargar](https://git-scm.com/)
3. Java JDK 8+ (para Allure) [Descargar](https://www.oracle.com/java/technologies/javase-jdk11-downloads.html)

### macOS
1. Python 3.8+
```bash
brew install python

2. Git

bash
brew install git

3. Java

bash
brew install openjdk
Instalación
Clonar el repositorio

bash
git clone https://github.com/tu-usuario/test-avianca.git
cd test-automation-avianca
Crear entorno virtual

bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS
python3 -m venv venv
source venv/bin/activate
Instalar dependencias

bash
pip install -r requirements.txt
Instalar Allure

bash
# Windows (usando scoop)
scoop install allure

# macOS (usando brew)
brew install allure
Configuración
Variables de Entorno (Opcional)
bash
# Windows
set BROWSER=chrome
set HEADLESS=false

# macOS
export BROWSER=chrome
export HEADLESS=false
Ejecución de Pruebas
Ejecutar todas las pruebas
bash
python run_tests.py
Ejecutar pruebas específicas
bash
# Solo pruebas de booking
pytest tests/booking_flow/ -v

# Solo pruebas de UI
pytest tests/ui_tests/ -v

# Con marcadores
pytest -m booking -v
pytest -m login -v
Ejecutar en navegador específico
bash
# Chrome (default)
pytest tests/ -v

# Firefox
set BROWSER=firefox
pytest tests/ -v
Casos de Prueba Implementados
Caso 1: Booking One-way con todos los tipos de pasajeros

Caso 2: Booking Round-trip con tarifas mixtas

Caso 3: Login y búsqueda de vuelos

Caso 4: Verificación de cambio de idioma

Caso 5: Verificación de cambio de POS

Caso 6: Redirecciones del Header

Caso 7: Redirecciones del Footer

Reportes
Reportes Allure
bash
# Generar reporte
allure generate reports/allure-results -o reports/allure-report --clean

# Abrir reporte
allure open reports/allure-report
Base de Datos
Los resultados se almacenan en test_results.db

bash
sqlite3 test_results.db "SELECT * FROM test_results;"
Estructura del Proyecto
text
test-automation-avianca/
├── pages/booking_flow/     # Page Objects para flujo de booking
├── tests/booking_flow/     # Casos de prueba de booking
├── tests/ui_tests/         # Pruebas de UI
├── utils/                  # Utilidades y configuraciones
├── reports/                # Reportes y evidencias
└── config files           # Configuración del proyecto
Troubleshooting
Problemas comunes
Error de WebDriver

Verificar que Chrome/Firefox estén actualizados

Ejecutar webdriver-manager update

Problemas con Allure

Verificar que Java esté instalado

Verificar versión de Allure

Soporte
Para problemas específicos, revisar los logs en logs/ y reportes en reports/´´´