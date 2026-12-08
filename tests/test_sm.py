import importlib.resources
import sqlite3
import subprocess
import sys

import genesis_sm
from genesis_sm.state_machine import DEFAULT_CONFIG, load_config


def test_version():
    assert genesis_sm.__version__ == "0.0.1.dev4"


def test_load_config_defaults(tmp_path):
    cfg = load_config(str(tmp_path / "nonexistent.json"))
    assert cfg["phases"] == DEFAULT_CONFIG["phases"]
    assert cfg["max_iterations"] == DEFAULT_CONFIG["max_iterations"]


def test_load_config_override(tmp_path):
    cfg_file = tmp_path / "custom.json"
    cfg_file.write_text('{"max_iterations": 5}')
    cfg = load_config(str(cfg_file))
    assert cfg["max_iterations"] == 5
    assert cfg["phases"] == DEFAULT_CONFIG["phases"]


def test_schema_sql_valid():
    schema = importlib.resources.files("genesis_sm").joinpath("schema.sql").read_text()
    conn = sqlite3.connect(":memory:")
    conn.executescript(schema)
    tables = {
        row[0]
        for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    }
    assert len(tables) > 0
    conn.close()


def test_cli_help():
    result = subprocess.run(
        [sys.executable, "-m", "genesis_sm.cli", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "sm" in result.stdout.lower() or "usage" in result.stdout.lower()
