"""Reads the constants out of featurescript/SwervoModule.fs, so the requirement tests check the real numbers.

Lengths come out in millimetres, angles in degrees, everything else as a plain number, bool, string or list.
Bound specs (`{ (millimeter) : [min, default, max] }`) come out as their default. Anything this little
parser can't evaluate (colors, expressions that call FeatureScript functions) is skipped.
"""
import pathlib
import re

FS_PATH = pathlib.Path(__file__).resolve().parent.parent / "featurescript" / "SwervoModule.fs"


def _strip_comments(text):
    out = []
    for line in text.splitlines():
        in_str = False
        cut = len(line)
        for i, ch in enumerate(line):
            if ch == '"':
                in_str = not in_str
            elif not in_str and line.startswith("//", i):
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)


def _balanced(text, start):
    """The text from text[start] (an opening bracket) to its matching close."""
    depth = 0
    in_str = False
    for i in range(start, len(text)):
        ch = text[i]
        if ch == '"':
            in_str = not in_str
        elif not in_str:
            if ch in "{[(":
                depth += 1
            elif ch in "}])":
                depth -= 1
                if depth == 0:
                    return text[start:i + 1]
    raise ValueError("unbalanced")


def _py(expr):
    expr = expr.strip()
    expr = re.sub(r"\bmillimeter\b", "1", expr)
    expr = re.sub(r"\bmeter\b", "1000", expr)
    expr = re.sub(r"\bdegree\b", "1", expr)
    expr = re.sub(r"\btrue\b", "True", expr)
    expr = re.sub(r"\bfalse\b", "False", expr)
    expr = expr.replace("{", "{").replace("}", "}")
    return expr


def _eval(expr, env):
    return eval(_py(expr), {"__builtins__": {}}, env)  # noqa: S307 (our own source file)


def load(path=FS_PATH):
    text = _strip_comments(pathlib.Path(path).read_text())
    consts = {}
    for m in re.finditer(r"^const\s+([A-Z][A-Z0-9_]*)\s*=\s*", text, re.M):
        name = m.group(1)
        rest = text[m.end():]
        if rest.startswith("{"):
            body = _balanced(rest, 0)
            bound = re.match(r"\{\s*\(\s*(\w+)\s*\)\s*:\s*\[([^\]]*)\]\s*\}", body)
            if bound:
                vals = [float(v) for v in bound.group(2).split(",")]
                consts[name] = vals[1]
                continue
            # a map: "key" : value, ... (values may be lists)
            inner = body[1:-1]
            entries = {}
            i = 0
            while True:
                km = re.compile(r'\s*"(\w+)"\s*:\s*').match(inner, i)
                if not km:
                    break
                j = km.end()
                depth = 0
                in_str = False
                k = j
                while k < len(inner):
                    ch = inner[k]
                    if ch == '"':
                        in_str = not in_str
                    elif not in_str:
                        if ch in "[({":
                            depth += 1
                        elif ch in "])}":
                            depth -= 1
                        elif ch == "," and depth == 0:
                            break
                    k += 1
                try:
                    entries[km.group(1)] = _eval(inner[j:k], dict(consts))
                except Exception:
                    pass
                i = k + 1
            consts[name] = entries
        else:
            end = rest.index(";")
            try:
                consts[name] = _eval(rest[:end], dict(consts))
            except Exception:
                pass
    return consts


def source(path=FS_PATH):
    return pathlib.Path(path).read_text()
