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

load("@score_docs_as_code//:docs.bzl", "docs_bundle")

# Export only this feature so consumers can select their implemented scope.
docs_bundle(
    name = "docs",
    external_needs = [
        "//docs/features/baselibs:docs",
        "//docs/features/communication:docs",
        "//docs/requirements:docs",
        "@score_process_description//:docs",
    ],
    root_docs = "//:docs",
    source_dir = ".",
    visibility = ["//visibility:public"],
)

# Public source for score_logging's TRLC import.
exports_files(
    ["requirements/index.rst"],
    visibility = ["//visibility:public"],
)
