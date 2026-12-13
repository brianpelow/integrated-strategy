# 0001. Revisions are versioned, and earlier versions stay readable

**Status:** Accepted (December 2026)

## Context

The first version of this document was published in May 2026. By December, the guidance it relied on had changed: SR 26-2 replaced SR 11-7 and placed generative and agentic AI outside its scope. A strategy document that is edited silently loses the record of what it argued and when, which is the same failure the governance framework warns about in AI systems.

## Decision

A substantive revision gets a new version number and a "Changes in Version" list at the end. The previous version is preserved unchanged under `versions/`, the current version keeps the filename every link points to, and each release is recorded in the CHANGELOG.

## Consequences

**Gained:** A reader can see what changed and compare it with what was said before. Links never break.

**Accepted:** Two copies of the text live in the repository.

**Guarded:** Tests check the version line, that every relative link resolves, that earlier versions exist, that review markers such as [A1] never reach the published text, and that the current version lists its changes.
