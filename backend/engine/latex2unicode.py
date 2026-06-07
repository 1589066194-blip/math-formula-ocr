"""Convert LaTeX math expressions to Unicode text."""

import re

SUPERSCRIPT_MAP = {
    "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴",
    "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
    "n": "ⁿ", "i": "ⁱ", "+": "⁺", "-": "⁻", "=": "⁼",
    "(": "⁽", ")": "⁾",
}

SUBSCRIPT_MAP = {
    "0": "₀", "1": "₁", "2": "₂", "3": "₃", "4": "₄",
    "5": "₅", "6": "₆", "7": "₇", "8": "₈", "9": "₉",
    "n": "ₙ", "i": "ᵢ", "x": "ₓ", "=": "₌", "+": "₊", "-": "₋",
}

GREEK_MAP = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ",
    "epsilon": "ε", "zeta": "ζ", "eta": "η", "theta": "θ",
    "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ",
    "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
    "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ",
    "chi": "χ", "psi": "ψ", "omega": "ω",
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ",
    "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Upsilon": "Υ",
    "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω",
}

MATHBB_MAP = {
    "A": "𝔸", "B": "𝔹", "C": "ℂ", "D": "𝔻", "E": "𝔼",
    "F": "𝔽", "G": "𝔾", "H": "ℍ", "I": "𝕀", "J": "𝕁",
    "K": "𝕂", "L": "𝕃", "M": "𝕄", "N": "ℕ", "O": "𝕆",
    "P": "ℙ", "Q": "ℚ", "R": "ℝ", "S": "𝕊", "T": "𝕋",
    "U": "𝕌", "V": "𝕍", "W": "𝕎", "X": "𝕏", "Y": "𝕐", "Z": "ℤ",
}

SYMBOL_MAP = {
    "times": "×", "div": "÷", "pm": "±", "mp": "∓",
    "cdot": "·", "cdots": "⋯", "ldots": "…", "vdots": "⋮",
    "infty": "∞", "partial": "∂", "nabla": "∇",
    "int": "∫", "iint": "∬", "oint": "∮",
    "sum": "∑", "prod": "∏", "coprod": "∐",
    "leq": "≤", "geq": "≥", "neq": "≠", "approx": "≈",
    "equiv": "≡", "propto": "∝", "sim": "∼", "simeq": "≃",
    "rightarrow": "→", "leftarrow": "←", "Rightarrow": "⇒",
    "Leftarrow": "⇐", "leftrightarrow": "↔", "mapsto": "↦",
    "forall": "∀", "exists": "∃", "neg": "¬",
    "in": "∈", "notin": "∉", "ni": "∋", "subset": "⊂",
    "supset": "⊃", "subseteq": "⊆", "supseteq": "⊇",
    "cup": "∪", "cap": "∩", "setminus": "∖",
    "emptyset": "∅", "varnothing": "∅",
    "angle": "∠", "triangle": "△", "square": "□", "circ": "∘",
    "oplus": "⊕", "otimes": "⊗", "odot": "⊙",
    "parallel": "∥", "perp": "⊥",
    "to": "→", "gets": "←",
}


def latex_to_unicode(latex: str) -> str:
    """Convert a LaTeX math expression to Unicode text.

    Args:
        latex: LaTeX math string (without $ delimiters).

    Returns:
        Unicode representation approximating the math expression.

    Examples:
        >>> latex_to_unicode(r"\\sqrt{x^2 + y^2}")
        '√(x² + y²)'
        >>> latex_to_unicode(r"\\frac{a}{b}")
        '(a)/(b)'
        >>> latex_to_unicode(r"\\alpha + \\beta = \\gamma")
        'α + β = γ'
    """
    result = latex.strip()

    # Remove surrounding $$ or $
    result = re.sub(r"^\$\$?|\$\$?$", "", result)

    # Convert \\frac{a}{b} → (a)/(b)
    def _frac_sub(m: re.Match) -> str:
        num = latex_to_unicode(m.group(1))
        den = latex_to_unicode(m.group(2))
        return f"({num})/({den})"

    result = re.sub(
        r"\\frac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}",
        _frac_sub, result,
    )

    # Convert ^{...} superscript
    def _sup_sub(m: re.Match) -> str:
        inner = latex_to_unicode(m.group(1))
        return "".join(SUPERSCRIPT_MAP.get(c, c) for c in inner)

    result = re.sub(r"\^\{([^{}]+)\}", _sup_sub, result)

    # Convert ^{single} superscript
    def _sup_single(m: re.Match) -> str:
        return SUPERSCRIPT_MAP.get(m.group(1), m.group(1))

    result = re.sub(r"\^([a-zA-Z0-9+\-=()])", _sup_single, result)

    # Convert _{...} subscript
    def _sub_sub(m: re.Match) -> str:
        inner = latex_to_unicode(m.group(1))
        return "".join(SUBSCRIPT_MAP.get(c, c) for c in inner)

    result = re.sub(r"_\{([^{}]+)\}", _sub_sub, result)

    # Convert _{single} subscript
    def _sub_single(m: re.Match) -> str:
        return SUBSCRIPT_MAP.get(m.group(1), m.group(1))

    result = re.sub(r"_([a-zA-Z0-9])", _sub_single, result)

    # Convert \\sqrt{...} → √(...)
    def _sqrt_sub(m: re.Match) -> str:
        inner = latex_to_unicode(m.group(1))
        return f"√({inner})"

    result = re.sub(
        r"\\sqrt\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}",
        _sqrt_sub, result,
    )

    # Convert \\sqrt[n]{...} → ⁿ√(...)
    def _nsqrt_sub(m: re.Match) -> str:
        n = "".join(SUPERSCRIPT_MAP.get(c, c) for c in m.group(1))
        inner = latex_to_unicode(m.group(2))
        return f"{n}√({inner})"

    result = re.sub(
        r"\\sqrt\[([^\]]+)\]\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}",
        _nsqrt_sub, result,
    )

    # Replace \\mathbb{X} characters
    def _mathbb_sub(m: re.Match) -> str:
        return MATHBB_MAP.get(m.group(1), m.group(1))

    result = re.sub(r"\\mathbb\{([a-zA-Z0-9])\}", _mathbb_sub, result)

    # Strip other formatting commands: \\mathcal, \\mathbf, \\mathit, \\mathrm, \\mathsf, \\mathtt
    for fmt_cmd in ("mathcal", "mathbf", "mathit", "mathrm", "mathsf", "mathtt", "bm", "textrm"):
        pattern = r"\\" + fmt_cmd + r"\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}"
        result = re.sub(pattern, r"\1", result)

    # Replace Greek letters
    for latex_cmd, unicode_char in GREEK_MAP.items():
        result = re.sub(rf"\\{latex_cmd}\b", unicode_char, result)

    # Replace symbols (longer commands first to avoid partial matches)
    for latex_cmd in sorted(SYMBOL_MAP.keys(), key=len, reverse=True):
        unicode_char = SYMBOL_MAP[latex_cmd]
        result = result.replace("\\" + latex_cmd, unicode_char)

    # Remove remaining LaTeX braces
    result = result.replace("{", "").replace("}", "")

    # Clean up whitespace
    result = re.sub(r"\s+", " ", result).strip()

    return result
