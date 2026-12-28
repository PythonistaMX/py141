# Estructuras de Datos y Algoritmia (Py141)

[Python](https://www.python.org/) [Codespaces](https://github.com/features/codespaces) [License](LICENSE)

> Estado: 🛠️ En construcción | Nivel: Intermedio

Este repositorio contiene el material oficial del curso Py141, enfocado en **estructuras de datos y algoritmia** con *Python*. Es la continuación de [Py121](https://github.com/PythonistaMX/py121).

## 🗺️ Ruta de Aprendizaje

Este curso forma parte de la serie **Fundamentos de Python (py1xx)**:

| Curso | Título | Estado |
| :---: | :--- | :--- |
| **py101** | Introducción a Python 3 | Prerrequisito |
| **py111** | POO con Python 3 | Prerrequisito |
| **py121** | Biblioteca estándar de Python | Prerrequisito |
| **py131** | Acceso a Datos con Python | Siguiente paso |
| **py141** | Estructuras de Datos y Algoritmia | ✅ **Este curso** |

## 🚀 Acerca del Curso

Un curso sobre estructuras de datos y algoritmos con la biblioteca estándar de *Python*. Al completarlo serás capaz de:

*   **Elegir la estructura adecuada** (`collections`, montículos, arreglos) según el costo de sus operaciones.
*   **Analizar la complejidad** de un algoritmo con la notación *O* y aplicar búsqueda y ordenamiento.
*   **Usar herramientas numéricas** de la biblioteca estándar (`random`, `statistics`, `decimal`, `fractions`) en apoyo de esos algoritmos.

El temario completo se publicará por etapas. Esta primera versión incluye el cuaderno de colecciones avanzadas, que pasa a este curso desde *py121*.

## 📅 Temario

*   `01` - [Colecciones avanzadas](01_colecciones_avanzadas.ipynb)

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
