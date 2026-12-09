"""Fast checks on the files of `material/`: no environment to install."""

import re

import pytest

from conftest import COURSE, MATERIAL, run, step_dir, tree_files

WORKFLOWS = sorted(MATERIAL.glob("**/.github/**/*")) + sorted((COURSE / ".github").glob("**/*"))


@pytest.mark.parametrize("step", ["3.pre-commit", "4.documentation", "5.long-run", "6.packaging"])
def test_material_required_files_in_solution(step: str) -> None:
    """The files given to the learner are also in the solution of the step."""
    required = tree_files(step_dir(step) / "required_files")
    solution = tree_files(step_dir(step) / "solution")
    missing = sorted(path for path in required if path not in solution)
    assert not missing, f"missing from the solution: {missing}"
    different = sorted(path for path in required if required[path] != solution[path])
    assert not different, f"different in the solution: {different}"


def test_material_workflows_location() -> None:
    """GitHub only runs workflows stored in `.github/workflows/`."""
    misplaced = [
        path.relative_to(COURSE).as_posix()
        for path in WORKFLOWS
        if path.is_file() and (path.parent.name != "workflows" or path.suffix not in {".yml", ".yaml"})
    ]
    assert not misplaced, f"not in .github/workflows/: {misplaced}"


def test_material_actionlint() -> None:
    """actionlint, with shellcheck on the `run` scripts, accepts every workflow."""
    files = [str(path) for path in WORKFLOWS if path.is_file()]
    run(["actionlint", "-no-color", *files], COURSE, course_env=True)


def test_material_not_copied_in_chapters() -> None:
    """The pages and the slides show the files of `material/` with `<<< @/...`, not with copies that drift."""
    chapters = {path: path.read_text() for root in ("docs", "slides") for path in sorted((COURSE / root).rglob("*.md"))}
    copies = []
    for path in sorted(MATERIAL.rglob("*")):
        if not path.is_file() or path.suffix not in {".yml", ".yaml", ".json", ".toml", ".py", ".sh", ".bat"}:
            continue
        content = path.read_text().strip()
        if content.count("\n") < 5:
            continue
        copies += [
            f"{chapter.relative_to(COURSE)} copies {path.relative_to(COURSE)}"
            for chapter, text in chapters.items()
            if content in text
        ]
    assert not copies, "include the file with <<< @/../material/...: " + "; ".join(copies)


def test_material_step2_workflow_replayed() -> None:
    """The `step2` job of replay.yml runs `pixi run -e test test`: the step 2 workflow must run the same command."""
    workflow = (step_dir("2.first-action/solution") / ".github/workflows/ci.yml").read_text()
    runs = [line.split("run:", 1)[1].strip() for line in workflow.splitlines() if line.strip().startswith(("run:", "- run:"))]
    assert runs == ["pixi run -e test test"], f"update the step2 job of .github/workflows/replay.yml: the workflow runs {runs}"


def test_pages_without_myst_directives() -> None:
    """VitePress shows a MyST directive such as `:::{note}` as plain text instead of failing the build."""
    directive = re.compile(r"^\s*(:{3,}|`{3,})\{[\w-]+\}", re.MULTILINE)
    found = [
        f"{path.relative_to(COURSE)}:{text.count(chr(10), 0, match.start()) + 1}"
        for root in ("docs", "slides")
        for path in sorted((COURSE / root).rglob("*.md"))
        if "node_modules" not in path.parts
        for text in [path.read_text()]
        for match in directive.finditer(text)
    ]
    assert not found, "MyST directive, use the VitePress syntax (::: info, ::: code-group, <<< @/...): " + ", ".join(found)


def test_slides_router_mode_hash() -> None:
    """GitHub Pages answers 404 to `slides/<deck>/2`: each deck must keep the slide number in the hash."""
    decks = sorted((COURSE / "slides").glob("*/slides.md"))
    missing = [str(deck.relative_to(COURSE)) for deck in decks if not re.search(r"^routerMode:\s*hash\s*$", deck.read_text(), re.MULTILINE)]
    assert decks, "no deck found in slides/"
    assert not missing, "add `routerMode: hash` to the headmatter of: " + ", ".join(missing)
