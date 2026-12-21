# *******************************************************************************
# Copyright (c) 2024 Contributors to the Eclipse Foundation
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

load("@score_docs_as_code//:docs.bzl", "docs", "docs_bundle")
load("@score_tools//cr_checker:cr_checker.bzl", "copyright_checker")

test_suite(
    name = "format.check",
    tests = ["//tools/format:format.check"],
)

alias(
    name = "format.fix",
    actual = "//tools/format:format.fix",
)

# The shared PR workflow runs //:copyright.check. The macro discovers its
# inputs through Git at the workspace root and exposes //:copyright.fix too.
copyright_checker(
    name = "copyright",
    visibility = ["//visibility:public"],
)

exports_files([
    "MODULE.bazel",
    "BUILD",
])

docs(
    external_needs = [
        "@score_docs_as_code//:needs_json_file",
        "@score_process_description//:needs_json_file",
    ],
)

# Expose the requirements for cross-repository use without a nested BUILD file,
# which would exclude them from //:docs' root-level glob.
exports_files(
    ["docs/features/log_and_trace/requirements/index.rst"],
    visibility = ["//visibility:public"],
)

# Preserve the previously published file label after flattening Log and Trace.
# Needs traceability is maintained separately through stable requirement IDs.
alias(
    name = "docs/features/log_and_trace/logging/requirements/index.rst",
    actual = ":docs/features/log_and_trace/requirements/index.rst",
    visibility = ["//visibility:public"],
)

# Selective platform specification bundle for reference integration.

docs_bundle(
    name = "features_ai_platform_architecture_bundle",
    srcs = ["docs/features/ai_platform/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_ai_platform_gen_ai_architecture_bundle",
    srcs = ["docs/features/ai_platform/gen_ai/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_ai_platform_gen_ai_requirements_bundle",
    srcs = ["docs/features/ai_platform/gen_ai/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_ai_platform_requirements_bundle",
    srcs = ["docs/features/ai_platform/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_baselibs_architecture_bundle",
    srcs = ["docs/features/baselibs/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_baselibs_requirements_bundle",
    srcs = ["docs/features/baselibs/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_code_generation_architecture_bundle",
    srcs = ["docs/features/code_generation/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_code_generation_requirements_bundle",
    srcs = ["docs/features/code_generation/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_communication_architecture_bundle",
    srcs = ["docs/features/communication/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_communication_ipc_requirements_bundle",
    srcs = ["docs/features/communication/ipc/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_communication_requirements_bundle",
    srcs = ["docs/features/communication/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_communication_some_ip_gateway_requirements_bundle",
    srcs = ["docs/features/communication/some_ip_gateway/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_configuration_config_mgmt_architecture_bundle",
    srcs = ["docs/features/configuration/config_mgmt/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_configuration_config_mgmt_requirements_bundle",
    srcs = ["docs/features/configuration/config_mgmt/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_crypto_architecture_bundle",
    srcs = ["docs/features/crypto/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_crypto_requirements_bundle",
    srcs = ["docs/features/crypto/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_daal_architecture_bundle",
    srcs = ["docs/features/daal/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_daal_requirements_bundle",
    srcs = ["docs/features/daal/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_diagnostics_architecture_bundle",
    srcs = ["docs/features/diagnostics/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_diagnostics_requirements_bundle",
    srcs = ["docs/features/diagnostics/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_feo_architecture_bundle",
    srcs = ["docs/features/feo/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_feo_requirements_bundle",
    srcs = ["docs/features/feo/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_lifecycle_architecture_bundle",
    srcs = ["docs/features/lifecycle/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_lifecycle_requirements_bundle",
    srcs = ["docs/features/lifecycle/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_log_and_trace_architecture_bundle",
    srcs = ["docs/features/log_and_trace/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_log_and_trace_requirements_bundle",
    srcs = ["docs/features/log_and_trace/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_orchestration_architecture_bundle",
    srcs = ["docs/features/orchestration/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_orchestration_requirements_bundle",
    srcs = ["docs/features/orchestration/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_persistency_architecture_bundle",
    srcs = ["docs/features/persistency/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_persistency_requirements_bundle",
    srcs = ["docs/features/persistency/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_time_architecture_bundle",
    srcs = ["docs/features/time/architecture/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "features_time_requirements_bundle",
    srcs = ["docs/features/time/requirements/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "stakeholder_requirements_bundle",
    srcs = ["docs/requirements/stakeholder/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "platform_aous_bundle",
    srcs = ["docs/requirements/platform_assumptions/index.rst"],
    external_needs = [
        "@score_process_description//:needs_json_file",
        "@score_docs_as_code//:needs_json_file",
    ],
    visibility = ["//visibility:public"],
)

docs_bundle(
    name = "platform_specification_bundle",
    bundles = [
        {
            "bundle": ":features_ai_platform_architecture_bundle",
            "mount_at": "features/ai_platform/architecture",
        },
        {
            "bundle": ":features_ai_platform_gen_ai_architecture_bundle",
            "mount_at": "features/ai_platform/gen_ai/architecture",
        },
        {
            "bundle": ":features_ai_platform_gen_ai_requirements_bundle",
            "mount_at": "features/ai_platform/gen_ai/requirements",
        },
        {
            "bundle": ":features_ai_platform_requirements_bundle",
            "mount_at": "features/ai_platform/requirements",
        },
        {
            "bundle": ":features_baselibs_architecture_bundle",
            "mount_at": "features/baselibs/architecture",
        },
        {
            "bundle": ":features_baselibs_requirements_bundle",
            "mount_at": "features/baselibs/requirements",
        },
        {
            "bundle": ":features_code_generation_architecture_bundle",
            "mount_at": "features/code_generation/architecture",
        },
        {
            "bundle": ":features_code_generation_requirements_bundle",
            "mount_at": "features/code_generation/requirements",
        },
        {
            "bundle": ":features_communication_architecture_bundle",
            "mount_at": "features/communication/architecture",
        },
        {
            "bundle": ":features_communication_ipc_requirements_bundle",
            "mount_at": "features/communication/ipc/requirements",
        },
        {
            "bundle": ":features_communication_requirements_bundle",
            "mount_at": "features/communication/requirements",
        },
        {
            "bundle": ":features_communication_some_ip_gateway_requirements_bundle",
            "mount_at": "features/communication/some_ip_gateway/requirements",
        },
        {
            "bundle": ":features_configuration_config_mgmt_architecture_bundle",
            "mount_at": "features/configuration/config_mgmt/architecture",
        },
        {
            "bundle": ":features_configuration_config_mgmt_requirements_bundle",
            "mount_at": "features/configuration/config_mgmt/requirements",
        },
        {
            "bundle": ":features_crypto_architecture_bundle",
            "mount_at": "features/crypto/architecture",
        },
        {
            "bundle": ":features_crypto_requirements_bundle",
            "mount_at": "features/crypto/requirements",
        },
        {
            "bundle": ":features_daal_architecture_bundle",
            "mount_at": "features/daal/architecture",
        },
        {
            "bundle": ":features_daal_requirements_bundle",
            "mount_at": "features/daal/requirements",
        },
        {
            "bundle": ":features_diagnostics_architecture_bundle",
            "mount_at": "features/diagnostics/architecture",
        },
        {
            "bundle": ":features_diagnostics_requirements_bundle",
            "mount_at": "features/diagnostics/requirements",
        },
        {
            "bundle": ":features_feo_architecture_bundle",
            "mount_at": "features/feo/architecture",
        },
        {
            "bundle": ":features_feo_requirements_bundle",
            "mount_at": "features/feo/requirements",
        },
        {
            "bundle": ":features_lifecycle_architecture_bundle",
            "mount_at": "features/lifecycle/architecture",
        },
        {
            "bundle": ":features_lifecycle_requirements_bundle",
            "mount_at": "features/lifecycle/requirements",
        },
        {
            "bundle": ":features_log_and_trace_architecture_bundle",
            "mount_at": "features/log_and_trace/architecture",
        },
        {
            "bundle": ":features_log_and_trace_requirements_bundle",
            "mount_at": "features/log_and_trace/requirements",
        },
        {
            "bundle": ":features_orchestration_architecture_bundle",
            "mount_at": "features/orchestration/architecture",
        },
        {
            "bundle": ":features_orchestration_requirements_bundle",
            "mount_at": "features/orchestration/requirements",
        },
        {
            "bundle": ":features_persistency_architecture_bundle",
            "mount_at": "features/persistency/architecture",
        },
        {
            "bundle": ":features_persistency_requirements_bundle",
            "mount_at": "features/persistency/requirements",
        },
        {
            "bundle": ":features_time_architecture_bundle",
            "mount_at": "features/time/architecture",
        },
        {
            "bundle": ":features_time_requirements_bundle",
            "mount_at": "features/time/requirements",
        },
        {
            "bundle": ":stakeholder_requirements_bundle",
            "mount_at": "requirements/stakeholder",
        },
        {
            "bundle": ":platform_aous_bundle",
            "mount_at": "requirements/platform_assumptions",
        },
    ],
    visibility = ["//visibility:public"],
)
