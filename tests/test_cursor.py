import pytest
import fullstack.cursor as mod

CASES = [
    ("cur_op_transform", (1,)),
    ("cur_offline_replay", (1,)),
    ("cur_color_unique", (1,)),
    ("cur_coord_convert", (1,)),
    ("cur_replay_timeline", (1,)),
    ("cur_conflict_merge", (1,)),
    ("load_cursor", (1,)),
    ("build_cursor", (1,)),
    ("render_cursor", (1,)),
    ("validate_cursor", (1,)),
    ("metrics_cursor", (1,)),
    ("audit_cursor", (1,)),
    ("fallback_cursor", (1,)),
    ("determinism_cursor", (1,)),
    ("replay_cursor", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
