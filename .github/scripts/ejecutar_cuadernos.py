#!/usr/bin/env python3
"""Ejecuta los cuadernos del curso con nbclient, sin guardar cambios.

Respeta las etiquetas raises-exception (error didáctico esperado) y
skip-execution (la celda no se ejecuta). Después de ejecutar, comprueba
que cada celda con raises-exception sí haya producido un error. Si la
carpeta soluciones/ no existe o aún no tiene cuadernos, se omite sin
fallo. No ejecuta ejercicios/: esas plantillas se validan aparte.

Si no hay cuadernos de lección ni de soluciones, el script avisa y
termina bien (el primer empujón puede traer solo la base). Para exigir
al menos un cuaderno de lección, ver EXIGIR_CUADERNOS_DE_LECCION y el
paso comentado del workflow, documentados en LEEME.md.
"""

from __future__ import annotations

import glob
import os
import sys

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

TIMEOUT_SEGUNDOS = 180

# Poner a True cuando el curso ya tenga el temario publicado y se
# deba fallar si no hay ningún cuaderno [0-9][0-9]_*.ipynb en la raíz.
# Alternativa: descomentar el paso del workflow descrito en LEEME.md.
EXIGIR_CUADERNOS_DE_LECCION = False


def listar_lecciones() -> list[str]:
    return [
        p
        for p in sorted(glob.glob("[0-9][0-9]_*.ipynb"))
        if "Copy" not in os.path.basename(p)
    ]


def listar_soluciones() -> list[str]:
    return [
        p
        for p in sorted(
            glob.glob(os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb"))
        )
        if "Copy" not in os.path.basename(p)
    ]


def listar_cuadernos() -> list[str]:
    return listar_lecciones() + listar_soluciones()


def avisar_soluciones() -> None:
    if not os.path.isdir("soluciones"):
        print("[EJECUCIÓN] La carpeta soluciones/ aún no existe; se omite.")
        return
    if not listar_soluciones():
        print("[EJECUCIÓN] No hay cuadernos en soluciones/; se omite esa carpeta.")


def etiquetas(cell) -> list[str]:
    return list((cell.metadata or {}).get("tags") or [])


def contar_omitidas(nb) -> int:
    return sum(
        1
        for cell in nb.cells
        if cell.cell_type == "code" and "skip-execution" in etiquetas(cell)
    )


def comprobar_errores_etiquetados(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        tags = etiquetas(cell)
        if "raises-exception" not in tags:
            continue
        if "skip-execution" in tags:
            continue
        salidas = cell.get("outputs") or []
        if not any(o.get("output_type") == "error" for o in salidas):
            fallas.append(
                f"{path} celda {i}: tiene raises-exception "
                "pero no produjo un error"
            )
    return fallas


def ejecutar(path: str) -> tuple[list[str], int]:
    nb = nbformat.read(path, as_version=4)
    omitidas = contar_omitidas(nb)
    cliente = NotebookClient(
        nb,
        timeout=TIMEOUT_SEGUNDOS,
        kernel_name="python3",
        allow_errors=False,
        skip_cells_with_tag="skip-execution",
        resources={"metadata": {"path": os.path.dirname(path) or "."}},
    )
    cliente.execute()
    return comprobar_errores_etiquetados(path, nb), omitidas


def main() -> int:
    lecciones = listar_lecciones()
    if not lecciones:
        if EXIGIR_CUADERNOS_DE_LECCION:
            print(
                "[EJECUCIÓN] No hay cuadernos de lección en la raíz.",
                file=sys.stderr,
            )
            return 1
        print(
            "::warning::No se encontraron cuadernos de lección "
            "([0-9][0-9]_*.ipynb) en la raíz; se omite esa ejecución."
        )

    rutas = listar_cuadernos()
    if not rutas:
        avisar_soluciones()
        print("[EJECUCIÓN] No hay cuadernos que ejecutar.")
        return 0

    avisar_soluciones()

    fallas: list[str] = []
    for path in rutas:
        try:
            etiquetadas, omitidas = ejecutar(path)
        except CellExecutionError as exc:
            print(f"[FAIL] {path}: {exc}")
            fallas.append(path)
            continue
        except Exception as exc:  # noqa: BLE001
            print(f"[FAIL] {path}: {type(exc).__name__}: {exc}")
            fallas.append(path)
            continue
        if etiquetadas:
            for item in etiquetadas:
                print(f"[FAIL] {item}")
            fallas.extend(etiquetadas)
            continue
        extra = (
            f" ({omitidas} celdas omitidas con skip-execution)"
            if omitidas
            else ""
        )
        print(f"[OK] {path}{extra}")

    if fallas:
        print("\n[EJECUCIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(f"[EJECUCIÓN] Se ejecutaron {len(rutas)} cuadernos sin error.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
