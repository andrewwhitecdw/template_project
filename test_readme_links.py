"""Regression test for README.md TOC link anchors."""
import re
from pathlib import Path


def test_readme_toc_links_have_matching_anchors():
    readme = Path("README.md").read_text()

    # Find table-of-contents link targets like [text](#anchor)
    toc_links = re.findall(r"\[([^]]+)\]\(#([a-zA-Z0-9_]+)\)", readme)
    toc_targets = {anchor for _, anchor in toc_links}

    # Find manual named anchors like <a name="anchor"></a>
    named_anchors = set(re.findall(r'<a name="([a-zA-Z0-9_]+)"></a>', readme))

    missing = toc_targets - named_anchors
    assert not missing, (
        f"README TOC links reference anchors that are not defined: {missing}\n"
        f"TOC targets: {toc_targets}\n"
        f"Named anchors: {named_anchors}"
    )


if __name__ == "__main__":
    test_readme_toc_links_have_matching_anchors()
