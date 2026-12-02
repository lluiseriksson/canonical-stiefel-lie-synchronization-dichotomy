import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_canonical_stiefel_lie_sync as v


def test_zero_float_ast_clean():
    rep = v.ast_audit_zero_float(ROOT / "scripts" / "verify_canonical_stiefel_lie_sync.py")
    assert rep["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert rep["violations"] == 0


def test_real_stiefel_canonical():
    res = v.verify_real_stiefel_canonical()
    assert res["St_R(2,4)"]["exact_formula_match"]
    assert res["St_R(3,5)"]["exact_formula_match"]
    assert res["St_R(2,3)_SO3_boundary"]["exact_formula_match"]


def test_quaternionic_stiefel_and_sp():
    res = v.verify_quaternionic_stiefel_and_sp()
    for k in ("Sp(1)", "Sp(2)", "St_H(2,3)", "Sp(3)"):
        assert res[k]["exact_formula_match"]


def test_complex_stiefel_and_su_d():
    rc = v.verify_complex_stiefel_exact()
    assert rc["St_C(2,3)"]["exact_formula_match"]
    rsu = v.verify_su_d_direct_matrices()
    assert rsu["SU(4)_center_iI4"]["T_SU"] == "0"
    assert rsu["SU(3)_generic"]["exact_formula_match"]


def test_symbolic_theorems_and_certificate():
    rs = v.verify_symbolic_theorems()
    assert rs["su3_deltoid_reduction_exact"]
    assert rs["su3_deltoid_cone_factorization_exact"]
    assert rs["su4_nine_term_sos_exact"]
    assert rs["su_d_Kn_center_trap_counts"]["SU(5)"]["counts"]["n=4"] == 14
    cert_path = ROOT / "data" / "verification_certificate.json"
    if cert_path.exists():
        data = json.loads(cert_path.read_text(encoding="utf-8"))
        assert len(data["master_sha256"]) == 64
