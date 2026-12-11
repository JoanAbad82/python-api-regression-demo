# Python REST API Regression Testing — Synthetic Demonstration

A small, inspectable example of functional API testing and controlled regression detection using Python's standard library.

This is an internal engineering demonstration developed with AI assistance using synthetic data. It is not a client project, a production service, or a claim of prior commercial integration experience.

## What the demonstration checks

The WSGI application in `api.py` simulates an item endpoint. `test_api.py` invokes the application in-process using `wsgiref.validate` and checks HTTP response status codes, JSON payloads, headers and data types.

| Test | Expected behavior |
| --- | --- |
| T01 | Valid item: HTTP 200 and exact JSON values |
| T02 | Invalid identifier: HTTP 400 and error payload |
| T03 | Missing item: HTTP 404 and error payload |
| T04 | Simulated dependency failure: HTTP 503 and error payload |
| T05 | Valid response: HTTP 200, JSON content type, content length, keys and value types |

## Recorded results

| Phase | Passed | Failed | Process exit |
| --- | ---: | ---: | ---: |
| Original | 5 | 0 | 0 |
| Deliberately introduced regression | 4 | 1 | 1 |
| Original restored byte-for-byte | 5 | 0 | 0 |

The controlled regression changed the simulated dependency-failure response from HTTP 503 to HTTP 200. T04 detected the mismatch. The same test suite was used in all three phases.

See [EVIDENCE.md](EVIDENCE.md) for the historical results, exact hashes and reproduction procedure. These results were recorded on 2026-12-02; they are not a new test run of this publication package.

## Run the baseline tests

Requirements: Python 3.9 or later (the application uses `str.removeprefix`). No third-party packages, network access or credentials are required. The exact Python version of the historical run is not asserted here. Use a disposable working copy and review the code before running it.

From the directory containing both Python files:

```sh
python3 -B test_api.py
```

On Windows, use `py -3 -B test_api.py` if the Python launcher is installed.

Expected result: five tests pass. See the controlled regression walkthrough in [EVIDENCE.md](EVIDENCE.md).

## Scope and limitations

- Synthetic application, in-process WSGI only; no live HTTP socket traffic or external service integration.
- Five selected functional cases and one deliberately introduced regression. This is not exhaustive test coverage. The HTTP 405 branch has no dedicated test; identifier boundary cases are not exhaustively tested.
- The simulated dependency failure is not an actual dependency outage.
- No performance, load, security, production readiness or real customer-data claims are made.

## AI assistance and commercial scope

AI assistance was used to develop this demonstration and prepare its documentation. The sample illustrates the approach to reproducible testing, regression detection and evidence-based verification. For commercial projects, the permitted use of AI, human review, deliverables, acceptance criteria, intellectual property and payment conditions are agreed in advance.

## Files

- `api.py`: synthetic application.
- `test_api.py`: original five-case test suite.
- `EVIDENCE.md`: selected historical evidence and reproduction guide.
- `SHA256SUMS`: integrity manifest for the two Python files and public documentation.
