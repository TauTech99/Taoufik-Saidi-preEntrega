# PRUEBAAUTOMATIZACION

Proyecto de pruebas automatizadas E2E sobre [saucedemo.com](https://www.saucedemo.com/) usando **Python + Selenium + Pytest**.

## Estructura

```
PRUEBAAUTOMATIZACION/
├── .env                    # Variables de entorno (URL, credenciales, headless)
├── conftest.py             # Fixtures globales (driver, logged_in_driver)
├── requirements.txt        # Dependencias directas
├── README.md
├── report.html             # Reporte HTML de la última corrida
├── tests/
│   ├── __init__.py
│   └── test_saucedemo.py   # Casos de prueba (TC-001 a TC-007)
└── utils/
    ├── __init__.py
    └── helpers.py          # get_driver() y login()
```

## Requisitos

- Python 3.10+
- Google Chrome instalado (el chromedriver se descarga solo via `webdriver-manager`)

## Instalación

```bash
python -m venv venv
source venv/bin/activate          # Linux / macOS
# venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

El archivo `.env` viene incluido en el repo con los valores por defecto:

```env
BASE_URL=https://www.saucedemo.com/
SAUCE_USERNAME=standard_user
SAUCE_PASSWORD=secret_sauce
HEADLESS=false
```

> Como este proyecto es **demo** y las credenciales de saucedemo son públicas, el `.env` se sube al repo. En un proyecto real las credenciales irían fuera del control de versiones.

## Ejecutar las pruebas

Todas las pruebas:

```bash
pytest -v
```

Una sola prueba (por nombre completo):

```bash
pytest tests/test_saucedemo.py::test_TC001_login_exitoso -v
```

Filtrar por ID del caso de prueba (más cómodo):

```bash
pytest -k "TC005" -v             # solo TC-005
pytest -k "TC003 or TC004" -v    # varios a la vez
```

Con reporte HTML:

```bash
pytest --html=report.html --self-contained-html
```

En modo headless (sin abrir ventana de Chrome):

```bash
HEADLESS=true pytest -v
```

## Variables de entorno

| Variable          | Default                       | Descripción                       |
|-------------------|-------------------------------|-----------------------------------|
| `BASE_URL`        | `https://www.saucedemo.com/`  | URL bajo prueba                   |
| `SAUCE_USERNAME`  | `standard_user`               | Usuario de saucedemo              |
| `SAUCE_PASSWORD`  | `secret_sauce`                | Contraseña de saucedemo           |
| `HEADLESS`        | `false`                       | `true` para ejecutar sin UI       |

## Casos de prueba

| ID      | Nombre                                       | Qué valida                                                              |
|---------|----------------------------------------------|-------------------------------------------------------------------------|
| TC-001  | `test_TC001_login_exitoso`                   | Login con usuario válido redirige a `/inventory.html`.                  |
| TC-002  | `test_TC002_titulo_pagina_inventario`        | El título de la página de inventario es **"Products"**.                 |
| TC-003  | `test_TC003_productos_visibles`              | La página muestra al menos un producto.                                 |
| TC-004  | `test_TC004_primer_producto_nombre_y_precio` | El primer producto es **"Sauce Labs Backpack"** a **$29.99**.           |
| TC-005  | `test_TC005_menu_lateral_contiene_opciones`  | Menú lateral con All Items, About, Logout y Reset App State.            |
| TC-006  | `test_TC006_filtro_ordenamiento_visible`     | El filtro de ordenamiento existe con sus 4 opciones (az, za, lohi, hilo). |
| TC-007  | `test_TC007_agregar_producto_al_carrito`     | Agregar producto actualiza el badge y aparece dentro del carrito.       |

## Reporte de ejecución

Después de correr `pytest --html=report.html --self-contained-html` queda un archivo **`report.html`** en la raíz del proyecto, autocontenido (CSS/JS embebido) — se puede abrir directamente con doble click en cualquier navegador.
