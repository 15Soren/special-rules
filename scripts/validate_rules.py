"""Validate the domain-only Egern rule sets in this repository."""
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"domain_set", "domain_suffix_set"}
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
DOMAIN = re.compile(rf"{LABEL}(?:\.{LABEL})+", re.ASCII)


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node):
    loader.flatten_mapping(node)
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in mapping:
            raise ValueError(f"Duplicate YAML field: {key}")
        mapping[key] = loader.construct_object(value_node)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping
)


def validate(path):
    data = yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueKeyLoader)
    if not isinstance(data, dict) or not data or set(data) - FIELDS:
        raise ValueError("Expected only nonempty domain_set/domain_suffix_set fields")
    seen = set()
    for field, entries in data.items():
        if not isinstance(entries, list) or not entries:
            raise ValueError(f"{field}: expected a nonempty list")
        for item in entries:
            if not isinstance(item, str) or len(item) > 253 or not DOMAIN.fullmatch(item):
                raise ValueError(f"Invalid domain: {item!r}")
            if item in seen:
                raise ValueError(f"Duplicate domain: {item}")
            seen.add(item)
    suffixes = data.get("domain_suffix_set", [])
    for domain in data.get("domain_set", []):
        if any(domain.endswith("." + suffix) for suffix in suffixes):
            raise ValueError(f"Exact domain already covered by suffix: {domain}")
    for domain in suffixes:
        if any(domain != suffix and domain.endswith("." + suffix) for suffix in suffixes):
            raise ValueError(f"Redundant domain suffix: {domain}")
    return len(seen)


def main():
    files = sorted((ROOT / "egern").glob("*.yaml"))
    if not files:
        print("No rule sets found", file=sys.stderr)
        return 1
    total = 0
    failed = False
    for path in files:
        try:
            count = validate(path)
            total += count
            print(f"OK {path.relative_to(ROOT)}: {count} rules")
        except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
            failed = True
            print(f"FAIL {path.relative_to(ROOT)}: {exc}", file=sys.stderr)
    print(f"{len(files)} files checked; {total} valid rules")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
