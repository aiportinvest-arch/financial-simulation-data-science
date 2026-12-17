# Chapter 18 Reporting Through Screens and Reports — code 2
from dataclasses import dataclass, replace

KINDS = {"public data", "model output", "screen fill", "example value", "unverified"}

@dataclass(frozen=True)          # cannot be changed after creation
class Figure:
    value: float
    unit: str
    kind: str                    # one of KINDS
    as_of: str                   # reference date
    definition: str              # what was counted (Chapter 17)
    verified: bool = False       # whether a model output passed validation

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"Unknown kind: {self.kind}")
        if not self.as_of or not self.definition:
            raise ValueError("A reference date and a definition are required")

    def line(self):
        if self.kind == "unverified":
            return f"{self.definition}: not yet checked, number not published"
        return (f"{self.definition} {self.value:g}{self.unit} "
                f"({self.kind}, as of {self.as_of})")

def psi_line(name, psi):
    level = "normal" if psi < 0.10 else "caution" if psi < 0.25 else "large"
    return (f"{name} distribution shift {psi:.2f} ({level}, threshold 0.25). "
            "Not a pass/fail verdict")

def range_line(what, lo, hi, basis):
    return f"{what}: {lo}~{hi} ({basis}). Not reduced to a single number"

def conclusion_figures(figs):
    """Selects only the numbers allowed in conclusion sentences."""
    return [f for f in figs
            if f.kind == "public data"
            or (f.kind == "model output" and f.verified)]

def model_inputs(columns):
    """Stops if a column the screen filled gets mixed into the model inputs."""
    bad = [c for c in columns if c.endswith("_filled")]
    if bad:
        raise ValueError(f"Filled values cannot be used as inputs: {bad}")
    return columns
