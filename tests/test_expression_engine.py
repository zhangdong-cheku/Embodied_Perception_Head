import sys
from pathlib import Path

SERVOPY = Path(__file__).resolve().parents[1] / "程序" / "ServoPY"
sys.path.insert(0, str(SERVOPY))
from expression_engine import (
    compile_batch_serial_command,
    load_servo_bounds,
    validate_expression_script,
)


def test_load_real_servo_config():
    bounds = load_servo_bounds(SERVOPY / "servo_config.json")
    assert len(bounds) == 16
    for ch, b in bounds.items():
        assert b.min_deg <= b.mid_deg <= b.max_deg


def test_compile_clamped_batch_command():
    bounds = load_servo_bounds(SERVOPY / "servo_config.json")
    cmd = compile_batch_serial_command({0: 180, 14: 10}, bounds)
    assert cmd == f"S0,{bounds[0].max_deg};14,{bounds[14].min_deg}\n"


def test_validate_builtin_expression_scripts():
    bounds = load_servo_bounds(SERVOPY / "servo_config.json")
    scripts = sorted((SERVOPY / "表情脚本").glob("*.txt"))
    assert len(scripts) >= 10
    total_cmds = 0
    for sc in scripts:
        cnt, _warns = validate_expression_script(sc, bounds)
        total_cmds += cnt
    assert total_cmds > 0
