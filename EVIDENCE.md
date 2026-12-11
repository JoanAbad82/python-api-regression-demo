# Historical evidence and reproduction

## Evidence record

The original demonstration was executed on 2026-12-02 in an isolated Linux environment with a read-only system directory, no host home directory or proc filesystem mounted, and only the loopback interface available. The application was tested in-process. This publication package contains byte-identical copies of the original application and test suite. The original internal runner and full logs are not distributed. The table and excerpt below summarize the preserved historical records; hashes of omitted artifacts are provenance references, not claims that those artifacts are included here.

| Case | Expected | Original | Mutant | Restored |
| --- | --- | --- | --- | --- |
| T01 | 200 and exact values | Pass | Pass | Pass |
| T02 | 400, invalid identifier | Pass | Pass | Pass |
| T03 | 404, missing item | Pass | Pass | Pass |
| T04 | 503, simulated dependency failure | Pass | Fail (200) | Pass |
| T05 | 200, keys, headers and value types | Pass | Pass | Pass |

14 of 15 test-case executions passed; the remaining failure was expected. One deliberately introduced mutant was detected. No overall coverage percentage or general reliability claim follows from this result.

Selected excerpt from the historical failure log (only the assertion and summary lines; paths and traceback omitted):

```text
AssertionError: Tuples differ: (200, {'error': 'dependency_unavailable'}) != (503, {'error': 'dependency_unavailable'})
Ran 5 tests in 0.002s
FAILED (failures=1)
```

## Source integrity (SHA-256)

| Artifact | SHA-256 | Included? |
| --- | --- | --- |
| api.py (original and restored) | `821ae4c5492dcc26cae280f62419ffbc87c3a17bbae29a122ff10417e83f7483` | Yes |
| test_api.py (all phases) | `0e94d615a8a6acab156b99e7b1649f343af2511ddc06fb68aabbc3501b147b8b` | Yes |
| api.py (temporary mutant) | `bd075e438001e1a7f730f666b6217e4f71b8e988aa74a474014563fc60a07689` | No |
| baseline.log and restored.log | `dd0561aa55cc02537d3281f55f4d7f2db512200f59856c1fb55a2e9798714644` | No |
| mutant.log | `36c4fa22904a7a94fb77e1f2bcec671999f9cf9379f0f1a933667a783a7eead4` | No |

The same test-suite hash was recorded for all three phases. The original and restored application hashes are identical. These hashes identify bytes; they do not prove execution independently of the historical records.

## Reproduce the controlled regression

Use a disposable copy of the two Python files, not an original working tree or a production system. Review them first. No additional packages are needed. The following manual procedure is adapted for portability from the original experiment; it does not recreate or certify the original isolation environment. It has not been executed during preparation of this package.

1. Run `python3 -B test_api.py` from the disposable directory. Expect 5/5 passing and exit code 0.
2. Save an untouched byte-for-byte copy of `api.py` as `api.original`. Keep that backup until restoration is verified.
3. In `api.py`, change only the failure-response line shown below (preserve all other bytes and line endings):

   Original:
   ```python
   return respond("503 Service Unavailable", {"error":"dependency_unavailable"})
   ```

   Mutant:
   ```python
   return respond("200 OK", {"error":"dependency_unavailable"})
   ```

4. Run `python3 -B test_api.py` in a new process. Expect only T04 to fail and exit code 1. Do not edit the tests to make the mutant pass.
5. Restore `api.py` from `api.original` byte-for-byte, even if the mutant run failed unexpectedly. Run the same suite again. Expect 5/5 passing and exit code 0.
6. Compare the SHA-256 values of the restored application and unchanged suite against the table above. On Linux, `sha256sum api.py test_api.py`; on Windows PowerShell, `Get-FileHash api.py,test_api.py -Algorithm SHA256`. A matching hash requires the original file bytes, including line endings.

If any result differs from the expected sequence, retain the local diagnostic information and report the discrepancy rather than claiming reproduction. The supplied historical evidence does not substitute for a new independent run.
