# Capítulo 18 Comunicar con pantallas e informes — code 2
from dataclasses import dataclass, replace

KINDS = {"dato público", "cálculo del modelo", "relleno de pantalla", "valor de ejemplo", "aún sin verificar"}

@dataclass(frozen=True)          # no se puede modificar después de creado
class Figure:
    value: float
    unit: str
    kind: str                    # uno de KINDS
    as_of: str                   # fecha de referencia
    definition: str              # qué se contó (capítulo 17)
    verified: bool = False       # si el cálculo del modelo pasó la validación

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"tipo desconocido: {self.kind}")
        if not self.as_of or not self.definition:
            raise ValueError("se necesitan fecha de referencia y definición")

    def line(self):
        if self.kind == "aún sin verificar":
            return f"{self.definition}: aún sin verificar, no se publica el número"
        return (f"{self.definition} {self.value:g}{self.unit} "
                f"({self.kind}, al {self.as_of})")

def psi_line(name, psi):
    level = "normal" if psi < 0.10 else "precaución" if psi < 0.25 else "grande"
    return (f"Cambio de distribución de {name}: {psi:.2f} ({level}, referencia 0.25). "
            "No es un dictamen de aprobado o reprobado")

def range_line(what, lo, hi, basis):
    return f"{what}: de {lo} a {hi} ({basis}). No se afirma un solo número"

def conclusion_figures(figs):
    """Elige solo los números que pueden usarse en una frase de conclusión."""
    return [f for f in figs
            if f.kind == "dato público"
            or (f.kind == "cálculo del modelo" and f.verified)]

def model_inputs(columns):
    """Se detiene si una columna rellenada por la pantalla se mezcla con los insumos del modelo."""
    bad = [c for c in columns if c.endswith("_filled")]
    if bad:
        raise ValueError(f"los valores rellenados no pueden ser insumos: {bad}")
    return columns
