#!/usr/bin/env python3
"""Build the Glee-fully Toolbox plugin: seven family skills from the reviewed Tool-ette skills.

The generated tree in plugins/glee-fully-toolbox holds one skill for each Tool
family. Every Tool-ette becomes a reference file inside its family's skill.
Edit capabilities/ or products/toolbox-plugin.json, then run this script.

    python scripts/build-toolbox-plugin.py            write the plugin and marketplaces
    python scripts/build-toolbox-plugin.py --check    fail if the committed files differ
    python scripts/build-toolbox-plugin.py --zip DIR  also write a deterministic ZIP
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = "products/toolbox-plugin.json"
# These sections describe where a skill came from. Runtime limits that lived in
# them are restated in the config, so a changed section needs a fresh review.
PROVENANCE = {"Source", "Sources and limits", "Scope and provenance", "Repository sources", "Original guide"}
NO_COPY = "Glee-fully Toolbox generated file. Edit the source, then run scripts/build-toolbox-plugin.py."


def packager(root):
    spec = importlib.util.spec_from_file_location("capability_packager", root / "scripts/package-capability-plugins.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split_skill(text, slug):
    match = re.match(r"\A---\n(.*?)\n---\n+(.*)\Z", text.replace("\r\n", "\n"), re.S)
    if not match:
        raise ValueError(f"Missing skill header: {slug}")
    kept, removed = [], []
    for section in re.split(r"(?m)^(?=## )", match.group(2)):
        heading = section.split("\n", 1)[0].removeprefix("## ").strip()
        (removed if section.startswith("## ") and heading in PROVENANCE else kept).append(section)
    return match.group(1), "".join(kept).strip(), "".join(removed).strip()


def short_name(slug):
    return re.sub(r"^gpt\d+[a-z]?-", "", slug)


def tool_files(root, pack, products, tool):
    """Return the reference files for one Tool-ette and its reviewed-section digest."""
    slug = tool["id"]
    directory = root / products[slug]["destination"]
    source = pack.read_file(root, directory / f"skills/{slug}/SKILL.md").decode("utf-8")
    header, body, removed = split_skill(source, slug)
    if pack.scalar(header, "license") != "MIT":
        raise ValueError(f"Expected an MIT skill: {slug}")
    if not removed:
        raise ValueError(f"Expected a provenance section: {slug}")
    reviewed = digest(removed)
    if tool.get("reviewedProvenance") != reviewed:
        raise ValueError(f"The provenance section of {slug} changed. Restate any runtime limit in "
                         f"{CONFIG}, then set reviewedProvenance to {reviewed}")
    resources = pack.workflow_resources(root, products[slug]) if "workflowRelease" in products[slug] else {}
    files = {}
    for path, data in resources.items():
        name = path.rsplit("/", 1)[-1]
        if name in files:
            raise ValueError(f"Two references share a name: {path}")
        body = body.replace(path, name)
        files[name] = data.replace(b"\r\n", b"\n")
    if "references/" in body.replace("under `references/`", ""):
        raise ValueError(f"Unresolved reference link in {slug}")
    body = body.replace(", included under `references/`,", ", in this folder,")
    if tool["limits"]:
        body += "\n\n## Limits for this reference\n\n" + "\n".join(f"- {item}" for item in tool["limits"])
    files[f"{short_name(slug)}.md"] = (body + "\n").encode("utf-8")
    for edit in tool.get("edits", []):
        old, new = edit["old"].encode("utf-8"), edit["new"].encode("utf-8")
        if sum(data.count(old) for data in files.values()) != 1:
            raise ValueError(f"A recorded edit no longer matches exactly once in {slug}: {edit['old'][:60]!r}")
        files = {name: data.replace(old, new) for name, data in files.items()}
    for name, data in files.items():
        if re.search(rb"(?:capabilities|inventory|governance|canon)/", data):
            raise ValueError(f"Repository path left in the runtime text of {slug}: {name}")
    return files


def family_skill(skill, version, titles):
    name = f"glee-fully-{skill['family']}"
    description = skill["description"]
    if len(description) > 1024 or len(name) > 64:
        raise ValueError(f"Header limit exceeded: {name}")
    lines = ["---", f"name: {name}", f"description: {json.dumps(description, ensure_ascii=False)}",
             "license: MIT", "metadata:", f'  version: "{version}"', '  author: "Jamie Hill"',
             '  origin: "OKHP3/glee-fullytools-foundry"', "---", "", f"<!-- {NO_COPY} -->", "",
             f"# Glee-fully {skill['title']}", "", skill["intro"], ""]
    if "first" in skill:
        lines += [skill["first"], ""]
    lines += ["## Pick one reference", "",
              "Read the one file that matches what the person wants to leave with, then do the work in this "
              "conversation. Open another file only when the first one doesn't cover part of the request. If two files "
              "fit equally well, ask one short question.", "",
              "| The person wants | Read |", "| --- | --- |"]
    lines += [f"| {tool['use']} | [{titles[tool['id']]}](references/{short_name(tool['id'])}.md) |"
              for tool in skill["tools"]]
    lines += ["", "The references began as separate helpers. When one mentions a handoff to another Tool-ette in "
              "this table, open that file and continue. For a Tool-ette that isn't listed here, name the Glee-fully "
              "family that fits and give the person a short brief they can paste.", "",
              "## Rules for every request", ""]
    lines += [f"- {rule}" for rule in skill["rules"]]
    lines += ["", "## Finish", "",
              "Give the finished record or draft first, then what's still unknown, then one small next step. Keep "
              "the tone warm and plain. Work from what the person supplied and label any estimate. Records last only "
              "as long as this conversation unless a tool saves them, so offer copy-ready text when they'll want it "
              "again. When they ask for only a message or a file, return just that. Never say something was saved, "
              "sent, scheduled, bought or posted unless a tool confirmed it.", ""]
    return name, "\n".join(lines)


def build(root):
    pack = packager(root)
    config = json.loads(pack.read_file(root, root / CONFIG))
    products = pack.registry(root)
    plugin = config["plugin"]
    base = f"plugins/{plugin['name']}"
    titles = {slug: product["displayName"] for slug, product in products.items()}
    listed = [tool["id"] for skill in config["skills"] for tool in skill["tools"]]
    expected = {slug for slug, product in products.items() if product["destination"].count("/") == 2}
    if len(listed) != len(set(listed)) or set(listed) != expected:
        raise ValueError(f"Every Tool-ette must appear once: {sorted(set(listed) ^ expected)}")
    files = {}
    for skill in config["skills"]:
        name, text = family_skill(skill, plugin["version"], titles)
        files[f"{base}/skills/{name}/SKILL.md"] = text.encode("utf-8")
        for tool in skill["tools"]:
            if products[tool["id"]]["destination"].split("/")[1] != skill["family"]:
                raise ValueError(f"{tool['id']} belongs to another family")
            for path, data in tool_files(root, pack, products, tool).items():
                target = f"{base}/skills/{name}/references/{path}"
                if target in files:
                    raise ValueError(f"Two references share a name: {target}")
                files[target] = data
    listing = plugin["listing"]
    if max(len(plugin["displayName"]), len(listing["shortDescription"])) > 30:
        raise ValueError("A plugin listing name or subtitle exceeds 30 characters")
    interface = {"displayName": plugin["displayName"], **listing, "developerName": plugin["author"]["name"],
                 "category": "Productivity", "capabilities": ["skills"], "logo": "./assets/icon.png",
                 "composerIcon": "./assets/icon.png"}
    shared = {key: plugin[key] for key in ("name", "version", "description", "author", "homepage",
                                           "repository", "license", "keywords")}
    documents = {
        f"{base}/plugin.json": {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **shared,
                                "extensions": {"com.openai": {"interface": interface}}},
        f"{base}/.codex-plugin/plugin.json": {**shared, "skills": "./skills/", "interface": interface},
        f"{base}/.claude-plugin/plugin.json": {**shared, "displayName": plugin["displayName"]},
        ".claude-plugin/marketplace.json": {
            "name": config["marketplace"]["name"], "description": config["marketplace"]["description"],
            "owner": plugin["author"],
            "plugins": [{"name": plugin["name"], "source": f"./{base}", "description": plugin["description"]}]},
        ".agents/plugins/marketplace.json": {
            "name": config["marketplace"]["name"], "interface": {"displayName": "Glee-fully"},
            "plugins": [{"name": plugin["name"], "source": {"source": "local", "path": f"./{base}"},
                         "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                         "category": "Productivity"}]},
    }
    for path, document in documents.items():
        files[path] = (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    icon = pack.read_file(root, root / plugin["icon"])
    files[f"{base}/assets/icon.png"] = icon
    files[f"{base}/LICENSE"] = pack.license_bytes(root, root / products["organized-life"]["destination"])
    return plugin, base, files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--zip", type=Path, metavar="DIR")
    args = parser.parse_args(argv)
    try:
        plugin, base, files = build(ROOT)
    except (KeyError, OSError, ValueError) as error:
        print(f"Toolbox plugin: {error}", file=sys.stderr)
        return 1
    folder = ROOT / base
    present = {p.relative_to(ROOT).as_posix() for p in folder.rglob("*") if p.is_file()} if folder.exists() else set()
    extra = sorted(present - set(files) - {f"{base}/README.md"})
    if args.check:
        stale = [p for p, data in files.items() if not (ROOT / p).is_file()
                 or (ROOT / p).read_bytes().replace(b"\r\n", b"\n") != data.replace(b"\r\n", b"\n")]
        if not (folder / "README.md").is_file():
            stale.append(f"{base}/README.md")
        if stale or extra:
            print("Toolbox plugin is out of date. Run scripts/build-toolbox-plugin.py.", *stale, *extra,
                  sep="\n- ", file=sys.stderr)
            return 1
    else:
        if extra:
            print("Unexpected files. Remove them, then rebuild.", *extra, sep="\n- ", file=sys.stderr)
            return 1
        for path, data in files.items():
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_bytes(data)
    if args.zip:
        args.zip.mkdir(parents=True, exist_ok=True)
        contents = {p.removeprefix(base + "/"): data for p, data in files.items() if p.startswith(base + "/")}
        contents["README.md"] = (folder / "README.md").read_bytes().replace(b"\r\n", b"\n")
        target = args.zip / f"{plugin['name']}-{plugin['version']}.zip"
        target.write_bytes(packager(ROOT).archive_bytes(contents))
        print(target)
    print(f"Toolbox plugin {'matches' if args.check else 'written'}: {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
