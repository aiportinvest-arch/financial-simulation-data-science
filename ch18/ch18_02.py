# 18장 화면과 리포트로 전하기 — 코드 2
from dataclasses import dataclass, replace

KINDS = {"공개 자료", "모형 계산", "화면 채움", "예시 값", "확인 전"}

@dataclass(frozen=True)          # 만든 뒤에는 못 바꾼다
class Figure:
    value: float
    unit: str
    kind: str                    # KINDS 가운데 하나
    as_of: str                   # 기준일
    definition: str              # 무엇을 셌는가(17장)
    verified: bool = False       # 모형 계산의 검증 통과 여부

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"모르는 종류: {self.kind}")
        if not self.as_of or not self.definition:
            raise ValueError("기준일과 정의가 필요함")

    def line(self):
        if self.kind == "확인 전":
            return f"{self.definition}: 확인 전이라 숫자를 싣지 않음"
        return (f"{self.definition} {self.value:g}{self.unit} "
                f"({self.kind}, {self.as_of} 기준)")

def psi_line(name, psi):
    level = "정상" if psi < 0.10 else "주의" if psi < 0.25 else "큼"
    return (f"{name} 분포 변화 {psi:.2f}({level}, 큼 기준 0.25). "
            "합격·불합격 판정이 아님")

def range_line(what, lo, hi, basis):
    return f"{what}: {lo}~{hi} ({basis}). 한 숫자로 단정하지 않음"

def conclusion_figures(figs):
    """결론 문장에 써도 되는 숫자만 고른다."""
    return [f for f in figs
            if f.kind == "공개 자료"
            or (f.kind == "모형 계산" and f.verified)]

def model_inputs(columns):
    """화면이 채운 열이 모형 입력에 섞이면 멈춘다."""
    bad = [c for c in columns if c.endswith("_filled")]
    if bad:
        raise ValueError(f"채운 값은 입력에 못 씀: {bad}")
    return columns
