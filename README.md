# VQE - Beryllium Hydride (BeH2) Ground State

> Find the ground state energy of beryllium hydride (BeH2) using the Variational Quantum Eigensolver. Uses a 6-qubit parity-mapped Hamiltonian with 15 representative Pauli terms from the STO-3G basis at ~1.3 A bond length. Demonstrates VQE scaling from 2 qubits (H2) to 4 qubits (LiH) to 6 qubits (BeH2). The full Hamiltonian has 164 terms (Kandala et al., Nature 549, 242, 2017).

## At a glance

| | |
|---|---|
| Slug | `vqe-beh2` |
| Qubits | 6 |
| Industries | chemistry |
| Techniques | vqe |
| Difficulty | intermediate |
| Computation model | gate |
| Access | `open` |
| License | Apache-2.0 |

## Circuit

```qasm
OPENQASM 2.0;
include "qelib1.inc";
qreg q[6];
creg c[6];
ry(0.1) q[0];
ry(0.0) q[1];
ry(0.1) q[2];
ry(0.0) q[3];
ry(0.1) q[4];
ry(0.0) q[5];
cx q[0], q[1];
cx q[2], q[3];
cx q[4], q[5];
cx q[1], q[2];
cx q[3], q[4];
measure q -> c;
```

## How to run

### Python SDK

```python
from openqc import OpenQC

qc = OpenQC(api_key="oqc_...")           # see openqc.io → Settings → API Keys
result = qc.algorithm.run("vqe-beh2", input_data={})
print(result)
```

`input_data` is required (use `{}` if the algorithm takes no parameters).
`run()` polls until the job completes; pass `wait=False` to return the job id immediately.

### HTTP API

```bash
curl -X POST https://openqc.io/v1/jobs/algorithms/vqe-beh2/run \
  -H "Authorization: Bearer $OPENQC_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input_data": {}, "backend": "auto"}'
```

Returns a job id; poll `GET /v1/jobs/{job_id}` until `status=completed`.

### CLI

A dedicated `openqc algorithm run ...` command is on the roadmap (Phase 9). Until then, use the SDK or HTTP examples above.

## References

- https://www.nature.com/articles/nature23879
- https://arxiv.org/abs/1704.05018

---
Maintained by the OpenQC team. See [CONTRIBUTING.md](https://github.com/openqc-io/algorithms-index/blob/main/CONTRIBUTING.md) for how to propose changes.
