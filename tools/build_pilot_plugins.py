#!/usr/bin/env python3
"""Rebuild the experimental 0.1.0 packages from pinned source snapshots."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_STORED

DESIGN = "game-design-method"
DEV = "game-development-method"
REVISIONS = {
    DESIGN: "64c2b0658deb0095326d52e34e21805ef728a518",
    DEV: "4db53ae28691b8bc75fc6185a4c67a7a65e54e49",
}
SEM_BASELINE = "a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e"
BLOBS = {
    DESIGN: {
        "design/pilot-method.md": "e7e5ed713b93cbdef11f80538d532e9aec84ab2a",
        "plugin/plugin.json": "c0f916f2da56d0ec9241f4518675b538fca5f1c1",
        "plugin/skills/game-design/SKILL.md": "52bb4bee4d53bfa7d25d4b94cf5d6148d944c3d7",
    },
    DEV: {
        "design/pilot-method.md": "7af317a9de92e3826c73693dbd7930e999b5fd7f",
        "plugin/plugin.json": "a7dba1c8645bfe9a820e1604ffa849ad0478e93b",
        "plugin/skills/game-development/SKILL.md": "a9367eecf5df1e6f7f67fc8813b18763ee1e5bd2",
    },
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_source(root, repo, path):
    data = (root / repo / path).read_bytes()
    git_blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    require(git_blob == BLOBS[repo][path], f"Source differs from pinned blob: {repo}/{path}")
    return data


def build(root, output, repo):
    skill = "game-design" if repo == DESIGN else "game-development"
    prefix = f"skills/{skill}/"
    mapping = {
        "plugin.json": (repo, "plugin/plugin.json"),
        prefix + "SKILL.md": (repo, "plugin/" + prefix + "SKILL.md"),
        prefix + "references/pilot-method.md": (repo, "design/pilot-method.md"),
    }
    if repo == DEV:
        mapping[prefix + "references/game-design-pilot.md"] = (DESIGN, "design/pilot-method.md")
    files = {dest: read_source(root, *source) for dest, source in mapping.items()}
    manifest = json.loads(files["plugin.json"])
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "Wrong schema")
    require(manifest["name"] == repo and manifest["version"] == "0.1.0", "Wrong identity/version")
    require(0 < len(interface["shortDescription"]) <= 30, "Invalid subtitle")
    require(interface["category"] in {"Creativity", "Developer Tools"}, "Invalid category")
    require(1 <= len(interface["defaultPrompt"]) <= 3 and all(0 < len(p) <= 128 for p in interface["defaultPrompt"]), "Invalid prompts")
    skill_text = files[prefix + "SKILL.md"].decode()
    # The controlled frontmatter consists of two simple YAML scalar fields.
    header = skill_text.split("---", 2)
    require(len(header) == 3 and not header[0] and header[1].startswith("\n"), "Invalid skill frontmatter")
    require(re.fullmatch(r"\nname: " + skill + r"\ndescription: [^\n]+\n", header[1]), "Invalid skill metadata")
    for link in re.findall(r"\[[^\]]+\]\((references/[^)]+)\)", skill_text):
        require(prefix + link in files, f"Missing reference {link}")
    provenance = {
        "schema_version": 1,
        "status": "experimental-pilot",
        "version": manifest["version"],
        "method_sources": {dest: {"repository": f"https://github.com/Oxelio/{source_repo}", "commit": REVISIONS[source_repo], "path": path, "git_blob": BLOBS[source_repo][path]} for dest, (source_repo, path) in sorted(mapping.items())},
        "sem_baseline": {"repository": "https://github.com/Oxelio/software-engineering-method", "commit": SEM_BASELINE, "bundled": False, "note": "Resolve adopted SEM sources through authorized context; no inter-plugin call is assumed."},
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())},
    }
    files["provenance.json"] = (json.dumps(provenance, indent=2, sort_keys=True) + "\n").encode()
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{repo}-0.1.0.zip"
    with ZipFile(archive, "w", compression=ZIP_STORED) as z:
        for path, data in sorted(files.items()):
            info = ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with ZipFile(archive) as z:
        require(z.testzip() is None and set(z.namelist()) == set(files), "Archive integrity/inventory failure")
        require(all(z.read(name) == data for name, data in files.items()), "Archive content differs")
    print(f"{archive}: {hashlib.sha256(archive.read_bytes()).hexdigest()} ({len(files)} files)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True, help="Parent of both pinned repository source directories")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--plugin", choices=(DESIGN, DEV, "both"), default="both")
    args = parser.parse_args()
    for repo in (DESIGN, DEV) if args.plugin == "both" else (args.plugin,):
        build(args.sources, args.output, repo)
