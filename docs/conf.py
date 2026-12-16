# *******************************************************************************
# Copyright (c) 2026 Contributors to the Eclipse Foundation
#
# See the NOTICE file(s) distributed with this work for additional
# information regarding copyright ownership.
#
# This program and the accompanying materials are made available under the
# terms of the Apache License Version 2.0 which is available at
# https://www.apache.org/licenses/LICENSE-2.0
#
# SPDX-License-Identifier: Apache-2.0
# *******************************************************************************

import re
from pathlib import Path
import subprocess

# Configuration file for the Sphinx documentation builder.

project = "S-CORE"
project_url = "https://eclipse-score.github.io/score"
version = "0.1"

# Read the package name from MODULE.bazel
module_file = Path(__file__).resolve().parent.parent / "MODULE.bazel"
module_content = module_file.read_text(encoding="utf-8")

match = re.search(
    r'\bmodule\s*\(\s*name\s*=\s*["\']([^"\']+)["\']',
    module_content,
)

if not match:
    raise ValueError("Could not determine module name from MODULE.bazel")

package_name = match.group(1)

def get_doc_version():
    try:
        # Use an exact Git tag if HEAD is tagged
        tag = subprocess.run(
            ["git", "describe", "--tags", "--exact-match"],
            capture_output=True,
            text=True,
            check=True,
            cwd=module_file.parent,
        )
        return tag.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "main"


doc_version = get_doc_version()

extensions = [
    # TODO: remove plantuml here once
    # https://github.com/useblocks/sphinx-needs/pull/1508 is merged and docs-as-code
    # is updated with new sphinx-needs version
    "sphinxcontrib.plantuml",
    "score_sphinx_bundle",
]

# Preserve the published logging and tracing requirement/interface namespaces
# after consolidating their documentation under features/log_and_trace.
required_in_id = ["logging", "tracing"]

# Serve files from docs/_assets and load our own CSS overrides last so they win
# over the styles shipped by the score_docs_as_code bundle.
html_static_path = ["_assets"]
html_css_files = [
    "css/custom.css",
]

# Hide both sidebars on the users_guide landing page (left: html_sidebars, right: secondary_sidebar_items)
html_sidebars = {
    "users_guide/index": [],
}

html_theme_options = {
    "logo": {
        "text": f"{ package_name } | {doc_version}",
        "image_light": "Eclipse-S-CORE-colour-horizontal.png",
        "image_dark": "Eclipse-S-CORE-dark.png",
    },
    "secondary_sidebar_items": {
        "users_guide/index": [],
        "**": ["page-toc", "edit-this-page", "sourcelink"],
    },
}
