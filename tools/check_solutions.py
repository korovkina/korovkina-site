"""Проверяет примеры решений к задачам по Python (/problems/).

Запуск из корня сайта:
    python3 tools/check_solutions.py              # все сборники
    python3 tools/check_solutions.py lists.py     # один сборник

Решения лежат в content/problems/solutions/<файл сборника>, по блоку на задачу:
    # ===== 1
    nums = [5, 10, 15]      ← данные задачи, как в стартовом коде
    print(nums[3])          ← само решение
    # ===== 2
    ...
Решение — полная программа: её запускают, вывод сравнивают с «Ожидаемым выводом» из условия
так же, как на сайте (без пробелов в конце строк и пустых строк в конце).
Ещё проверяется, что строки с данными из стартового кода (имя = ...) есть в решении без изменений.
"""
import re
import subprocess
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_problems import SRC, TASK_HEAD, parse_task, solutions_of, split_source  # noqa: E402


def tasks_of(file):
    pairs = split_source((SRC / file).read_text())
    intro_doc, first_code = pairs[0]
    lines = intro_doc.split("\n")
    first = next(i for i, l in enumerate(lines) if TASK_HEAD.match(l.strip()) and i > 0 and not lines[i - 1].strip())
    docs = [("\n".join(lines[first:]), first_code)] + pairs[1:]
    return [parse_task(d, c) for d, c in docs]


def normalize(text):
    lines = [l.rstrip() for l in text.replace("\r\n", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def data_lines(code):
    """Строки с данными из стартового кода: присваивания на верхнем уровне и их продолжения."""
    out, cont = [], False
    for line in code.split("\n"):
        if re.match(r"^[A-Za-z_]\w*\s*=\s", line):
            out.append(line.rstrip())
            cont = line.rstrip().endswith(("[", "{", "(", ","))
        elif cont and line.strip():
            out.append(line.rstrip())
            cont = not line.strip().startswith(("]", "}", ")"))
        else:
            cont = False
    return out


def check(file, python):
    tasks, sols = tasks_of(file), solutions_of(file)
    bad = 0
    for t in tasks:
        n = t["num"]
        code = sols.get(n)
        if code is None:
            print(f"  {file} #{n}: нет решения")
            bad += 1
            continue
        missing = [l for l in data_lines(t["code"]) if l not in code.split("\n")]
        if missing:
            print(f"  {file} #{n}: в решении изменены данные: {missing[0]!r}")
            bad += 1
        run = subprocess.run([python, "-I", "-c", code], capture_output=True, text=True, timeout=20)
        got, want = normalize(run.stdout), normalize("\n".join(t["expected"]))
        if run.returncode or got != want:
            bad += 1
            print(f"  {file} #{n}: вывод не совпал")
            if run.stderr:
                print("    " + run.stderr.strip().splitlines()[-1])
            for i in range(max(len(got), len(want))):
                g = got[i] if i < len(got) else "<нет>"
                w = want[i] if i < len(want) else "<нет>"
                if g != w:
                    print(f"    строка {i + 1}: получено {g!r}, ожидалось {w!r}")
                    break
    extra = sorted(set(sols) - {t["num"] for t in tasks})
    if extra:
        print(f"  {file}: решения к несуществующим задачам {extra}")
        bad += 1
    print(f"{file}: задач {len(tasks)}, решений {len(sols)}, ошибок {bad}")
    return bad


def main():
    python = sys.executable
    files = sys.argv[1:] or [c["file"] for c in tomllib.loads((SRC / "problems.toml").read_text())["collections"]]
    total = sum(check(f, python) for f in files)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
