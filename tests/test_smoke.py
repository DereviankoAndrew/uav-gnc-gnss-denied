"""Smoke test: the package and its subpackages import, and core deps are installed."""

import importlib

import pytest

SUBPACKAGES = ["math", "dynamics", "sensors", "navigation", "control", "guidance", "sim"]


def test_package_imports():
    import gnc

    assert gnc.__version__


@pytest.mark.parametrize("name", SUBPACKAGES)
def test_subpackage_imports(name):
    importlib.import_module(f"gnc.{name}")


@pytest.mark.parametrize("dep", ["numpy", "scipy", "matplotlib", "yaml"])
def test_dependencies_available(dep):
    importlib.import_module(dep)
