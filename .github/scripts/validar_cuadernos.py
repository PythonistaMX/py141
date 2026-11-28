#!/usr/bin/env python3
"""Comprobaciones estáticas de los cuadernos, sin ejecutarlos.

Valida la estructura (nbformat), que no haya salidas guardadas, que el
pie incluya 2017-2027 y que, en los cuadernos principales y en
soluciones/, cada celda de código esté precedida por una celda Markdown
que empieza con «La siguiente celda» o «Las siguientes celdas».
Los enunciados de ejercicios/ solo se validan en estructura y sintaxis;
se admite el marcador ... de las plantillas y no se ejecutan.

También comprueba las etiquetas de omisión, al estilo de cd441: toda
celda con una etiqueta requiere-* (por ejemplo, requiere-red) debe
llevar también skip-execution, y toda celda omitida debe declarar un
motivo requiere-*. Si no hay cuadernos de lección, el script avisa y
termina bien, salvo que EXIGIR_CUADERNOS_DE_LECCION sea True.
"""

from __future__ import annotations

import ast
import glob
import os
import re
import sys

import nbformat

INTRO = re.compile(
    r"^[\s*>\-]*(La siguiente celda|Las siguientes celdas)"
)
PIE = "2017-2027"
COMANDOS_INSTALACION = {"pip", "pip3", "conda"}

# Poner a True cuando el curso ya tenga el temario publicado y se
# deba fallar si no hay ningún cuaderno [0-9][0-9]_*.ipynb en la raíz.
# Alternativa: descomentar el paso del workflow descrito en LEEME.md.
EXIGIR_CUADERNOS_DE_LECCION = False


def fuente(cell) -> str:
    src = cell.source
    if isinstance(src, list):
        return "".join(src)
    return src or ""


def etiquetas(cell) -> list[str]:
    return list((cell.metadata or {}).get("tags") or [])


def listar(patrones: list[str]) -> list[str]:
    rutas: list[str] = []
    for patron in patrones:
        rutas += sorted(glob.glob(patron))
    return [p for p in rutas if "Copy" not in os.path.basename(p)]


def lecciones_raiz() -> list[str]:
    return listar(["[0-9][0-9]_*.ipynb"])


def principales() -> list[str]:
    return listar(
        [
            "[0-9][0-9]_*.ipynb",
            os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb"),
        ]
    )


def enunciados() -> list[str]:
    return listar([os.path.join("ejercicios", "[0-9][0-9]_*.ipynb")])


def todos() -> list[str]:
    return principales() + enunciados()


def avisar_carpetas_opcionales() -> None:
    if not os.path.isdir("soluciones"):
        print("[VALIDACIÓN] La carpeta soluciones/ aún no existe; se omite.")
    elif not listar(
        [os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb")]
    ):
        print("[VALIDACIÓN] No hay cuadernos en soluciones/; se omite esa carpeta.")
    if not os.path.isdir("ejercicios"):
        print("[VALIDACIÓN] La carpeta ejercicios/ aún no existe; se omite.")
    elif not enunciados():
        print("[VALIDACIÓN] No hay cuadernos en ejercicios/; se omite esa carpeta.")


def fuente_para_compilar(fuente_celda: str) -> str:
    lineas = []
    for linea in fuente_celda.splitlines():
        texto = linea.lstrip()
        if texto.startswith(("%", "!")):
            continue
        primer = texto.split(None, 1)[0] if texto.strip() else ""
        if primer in COMANDOS_INSTALACION:
            continue
        lineas.append(linea)
    return "\n".join(lineas)


def empieza_con_cell_magic(texto: str) -> bool:
    for linea in texto.splitlines():
        if linea.strip():
            return linea.lstrip().startswith("%%")
    return False


def comprobar_salidas(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        salidas = cell.get("outputs") or []
        if salidas:
            fallas.append(f"{path} celda {i}: tiene salidas guardadas")
        if cell.get("execution_count") is not None:
            fallas.append(f"{path} celda {i}: tiene execution_count")
    return fallas


def comprobar_pie(path: str, nb) -> list[str]:
    textos = [fuente(c) for c in nb.cells]
    if any(PIE in t for t in textos):
        return []
    return [f"{path}: falta el pie {PIE}"]


def comprobar_introduccion(path: str, nb) -> list[str]:
    fallas: list[str] = []
    cells = nb.cells
    for i, cell in enumerate(cells):
        if cell.cell_type != "code":
            continue
        previa = cells[i - 1] if i else None
        texto = fuente(previa).lstrip("\n") if previa is not None else ""
        if (
            previa is not None
            and previa.cell_type == "markdown"
            and INTRO.search(texto)
        ):
            continue
        fallas.append(
            f"{path} celda {i}: no la precede una introducción "
            "«La siguiente celda…»"
        )
    return fallas


def comprobar_sintaxis(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        texto = fuente(cell)
        if empieza_con_cell_magic(texto):
            continue
        texto = fuente_para_compilar(texto)
        if not texto.strip():
            continue
        try:
            compile(
                texto,
                f"{path}[{i}]",
                "exec",
                flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT | ast.PyCF_ONLY_AST,
            )
        except SyntaxError as exc:
            fallas.append(f"{path} celda {i}: {exc.msg} (línea {exc.lineno})")
    return fallas


def comprobar_etiquetas_omision(path: str, nb) -> list[str]:
    """Toda celda con requiere-* debe tener skip-execution, y toda
    celda omitida debe declarar un motivo requiere-*."""
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        tags = etiquetas(cell)
        motivos = [t for t in tags if t.startswith("requiere-")]
        omitida = "skip-execution" in tags
        if motivos and not omitida:
            fallas.append(
                f"{path} celda {i}: tiene {', '.join(motivos)} "
                "pero le falta skip-execution"
            )
        if omitida and not motivos:
            fallas.append(
                f"{path} celda {i}: tiene skip-execution pero le falta "
                "una etiqueta requiere-* (por ejemplo, requiere-red)"
            )
    return fallas


def main() -> int:
    if not lecciones_raiz():
        if EXIGIR_CUADERNOS_DE_LECCION:
            print(
                "[VALIDACIÓN] No hay cuadernos de lección en la raíz.",
                file=sys.stderr,
            )
            return 1
        print(
            "::warning::No se encontraron cuadernos de lección "
            "([0-9][0-9]_*.ipynb) en la raíz; se omite esa comprobación."
        )

    avisar_carpetas_opcionales()

    rutas = todos()
    if not rutas:
        print("[VALIDACIÓN] No hay cuadernos que validar.")
        return 0

    fallas: list[str] = []
    lecciones = set(principales())
    for path in rutas:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        fallas.extend(comprobar_salidas(path, nb))
        fallas.extend(comprobar_pie(path, nb))
        if path in lecciones:
            fallas.extend(comprobar_introduccion(path, nb))
            fallas.extend(comprobar_etiquetas_omision(path, nb))
        else:
            fallas.extend(comprobar_sintaxis(path, nb))
        print(f"[OK] {path}")

    if fallas:
        print("\n[VALIDACIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(
        f"[VALIDACIÓN] Comprobaciones estáticas correctas "
        f"en {len(rutas)} cuadernos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
