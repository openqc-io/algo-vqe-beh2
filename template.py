"""Auto-generated template for vqe-beh2.

Migrated from legacy openqc-algorithms JSON. The QASM is inlined so the
sandbox (no file/network access) can execute it without reading circuit.qasm.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\nqreg q[6];\ncreg c[6];\nry(0.1) q[0];\nry(0.0) q[1];\nry(0.1) q[2];\nry(0.0) q[3];\nry(0.1) q[4];\nry(0.0) q[5];\ncx q[0], q[1];\ncx q[2], q[3];\ncx q[4], q[5];\ncx q[1], q[2];\ncx q[3], q[4];\nmeasure q -> c;"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
