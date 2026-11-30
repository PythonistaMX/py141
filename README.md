# Acceso a Datos con Python (Py141)

[Python](https://www.python.org/) [Codespaces](https://github.com/features/codespaces) [License](LICENSE)

> Estado: 🛠️ En construcción | Nivel: Intermedio

Este repositorio contiene el material oficial del curso Py141, enfocado en el **acceso a datos** con *Python*: formatos de intercambio, bases de datos y red. Es la continuación de [Py121](https://github.com/PythonistaMX/py121) y se relaciona con [Py131](https://github.com/PythonistaMX/py131).

## 🗺️ Ruta de Aprendizaje

Este curso forma parte de la serie **Fundamentos de Python (py1xx)**:

| Curso | Título | Estado |
| :---: | :--- | :--- |
| **py101** | Introducción a Python 3 | Prerrequisito |
| **py111** | POO con Python 3 | Prerrequisito |
| **py121** | Biblioteca estándar de Python | Prerrequisito |
| **py131** | Estructuras de Datos y Algoritmia | Prerrequisito recomendado |
| **py141** | Acceso a Datos con Python | ✅ **Este curso** |

## 🚀 Acerca del Curso

Un curso sobre cómo leer, escribir y consultar datos con *Python*. Al completarlo serás capaz de:

*   **Trabajar con formatos de intercambio** como CSV y JSON, y más adelante con otros formatos habituales.
*   **Consultar y actualizar bases de datos**, empezando por *SQLite* en la biblioteca estándar.
*   **Acceder a datos en la red** con las interfaces HTTP de la biblioteca estándar.

El temario completo se publicará por etapas. Esta primera versión incluye los cuadernos de CSV y JSON, *SQLite* y redes y HTTP, que pasan a este curso desde *py121*. Conservan su numeración original (06, 11 y 12) hasta la reorganización del temario. Las celdas del cuaderno 12 que requieren red no se ejecutan en la integración continua.

## 📅 Temario

*   `06` - [Datos CSV y JSON](06_datos_csv_json.ipynb)
*   `11` - [Bases de datos con SQLite](11_bases_datos_sqlite.ipynb)
*   `12` - [Redes y HTTP](12_redes_y_http.ipynb)

Los cuadernos de ejercicios y soluciones se encuentran en [`ejercicios/`](ejercicios/) y [`soluciones/`](soluciones/).

## 🛠️ Instalación y Uso

Este repositorio está configurado para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*. No se usa una máquina virtual.

1.  Haz clic en el botón **"Code"** (verde) arriba a la derecha.
2.  Ve a la pestaña **"Codespaces"**.
3.  Haz clic en **"Create codespace on main"**.

El entorno se iniciará automáticamente con *Python* 3.15 (según `.devcontainer/devcontainer.json`), las dependencias de `requirements.txt` y las extensiones de *Jupyter*. Abre los *notebooks* y ejecútalos en ese contenedor.

También puedes abrir el repositorio en *VS Code* y elegir **Reopen in Container**. *Jupyter* corre dentro del contenedor.

### Ejecución Local (Opcional)

Si prefieres trabajar en tu máquina:

1.  **Clonar el repositorio**
    ```bash
    git clone https://github.com/PythonistaMX/py141.git
    cd py141
    ```

2.  **Crear entorno virtual con *Python* 3.15 (Recomendado)**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar dependencias**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Iniciar Jupyter**
    ```bash
    jupyter lab
    ```

## 📝 Licencia

Este material es desarrollado y mantenido por **Pythonista®**.

Copyright © 2017-2027 Pythonista®. Este aviso aplica tanto al contenido como al código.

Este repositorio tiene **dos licencias**, según el tipo de material:

| Material | Licencia |
| :--- | :--- |
| **Contenido**: textos, explicaciones y celdas *Markdown* de los cuadernos (incluidos `ejercicios/` y `soluciones/`), este `README.md` y demás documentación | [Creative Commons Atribución 4.0 Internacional (CC-BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es) |
| **Código**: las celdas de código de los cuadernos y, cuando exista, la carpeta `src/` | [Licencia MIT](LICENSE) |

### Contenido: CC-BY 4.0

Eres libre de:

*   ✅ **Compartir** el material en cualquier medio o formato
*   ✅ **Adaptar**, remezclar y crear contenido derivado
*   ✅ **Usar** con fines comerciales

Con la condición de:

*   📌 **Atribución**: Debes dar crédito apropiado, proporcionar un enlace a la licencia e indicar si se han realizado cambios.

El pie de cada cuaderno indica esta licencia.

### Código: MIT

Puedes usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y vender copias del código, con la condición de incluir el aviso de derechos de autor y el texto de la licencia en todas las copias o partes sustanciales. El código se proporciona «tal cual», sin garantía de ningún tipo. Véase el archivo [LICENSE](LICENSE) para los términos completos.

---

&copy; Pythonista®. 2017-2027.
