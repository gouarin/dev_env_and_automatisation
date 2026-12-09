"""Fast checks on the files of `material/`: no environment to install."""

import re

import pytest
import yaml

from conftest import COURSE, MATERIAL, run, step_dir, tree_files

GITHUB_FILES = [
    path for path in sorted(MATERIAL.glob("**/.github/**/*")) + sorted((COURSE / ".github").glob("**/*")) if path.is_file()
]
# Files GitHub reads in .github/ besides the workflows: issue forms, their chooser, the pull request template
COMMUNITY = re.compile(r"\.github/(ISSUE_TEMPLATE/[\w.-]+\.(yml|yaml|md)|pull_request_template\.md)$", re.IGNORECASE)
WORKFLOWS = [path for path in GITHUB_FILES if not COMMUNITY.search(path.as_posix())]
ISSUE_FORMS = [path for path in GITHUB_FILES if path.parent.name == "ISSUE_TEMPLATE" and path.name != "config.yml"]
# The labels of a new GitHub repository: an issue form cannot add a label that does not exist
DEFAULT_LABELS = {"bug", "documentation", "duplicate", "enhancement", "good first issue", "help wanted", "invalid", "question", "wontfix"}
FORM_TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes", "upload"}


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
        if path.parent.name != "workflows" or path.suffix not in {".yml", ".yaml"}
    ]
    assert not misplaced, f"not in .github/workflows/: {misplaced}"


def test_material_actionlint() -> None:
    """actionlint, with shellcheck on the `run` scripts, accepts every workflow."""
    files = [str(path) for path in WORKFLOWS]
    run(["actionlint", "-no-color", *files], COURSE, course_env=True)


@pytest.mark.parametrize("form", ISSUE_FORMS, ids=lambda path: path.relative_to(MATERIAL).as_posix())
def test_material_issue_form(form) -> None:
    """GitHub ignores an issue form it cannot read, without telling why: check the rules of its form schema."""
    data = yaml.safe_load(form.read_text())
    assert {"name", "description", "body"} <= data.keys(), "an issue form needs `name`, `description` and `body`"
    labels = data.get("labels", [])
    labels = [label.strip() for label in labels.split(",")] if isinstance(labels, str) else labels
    unknown = [label for label in labels if label not in DEFAULT_LABELS]
    assert not unknown, f"labels missing from a new repository, GitHub would not add them: {unknown}"
    ids = []
    for element in data["body"]:
        assert element["type"] in FORM_TYPES, f"unknown element type {element['type']!r}"
        if element["type"] == "markdown":
            assert element["attributes"].get("value"), "a markdown element needs `attributes.value`"
            continue
        assert element["attributes"].get("label"), f"element {element.get('id')!r} needs `attributes.label`"
        if "id" in element:
            assert re.fullmatch(r"[\w-]+", element["id"]), f"id {element['id']!r}: letters, digits, `-` and `_` only"
            ids.append(element["id"])
        if element["type"] == "dropdown":
            options = element["attributes"]["options"]
            assert options and len(set(options)) == len(options), f"dropdown {element.get('id')!r}: options must be distinct"
    assert len(set(ids)) == len(ids), f"ids must be unique: {ids}"


def test_material_issue_chooser() -> None:
    """`config.yml` only accepts `blank_issues_enabled` and `contact_links` with a name, a url and an about."""
    configs = [path for path in GITHUB_FILES if path.parent.name == "ISSUE_TEMPLATE" and path.name == "config.yml"]
    assert configs, "no .github/ISSUE_TEMPLATE/config.yml in material/"
    for path in configs:
        data = yaml.safe_load(path.read_text())
        assert data.keys() <= {"blank_issues_enabled", "contact_links"}, f"{path}: unknown keys {data.keys()}"
        for link in data.get("contact_links", []):
            assert link.keys() == {"name", "url", "about"}, f"{path}: a contact link needs exactly name, url and about"


def test_material_readme_badges() -> None:
    """A workflow badge of the readme points to a workflow of the same solution: a renamed file gives a broken badge."""
    readme = (step_dir("7.readme-templates/solution") / "readme.md").read_text()
    badges = re.findall(r"actions/workflows/([\w.-]+)/badge\.svg", readme)
    assert badges, "the readme of step 7 has no workflow badge"
    workflows = step_dir("7.readme-templates/solution") / ".github" / "workflows"
    missing = [name for name in badges if not (workflows / name).is_file()]
    assert not missing, f"badges of workflows that do not exist: {missing}"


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
