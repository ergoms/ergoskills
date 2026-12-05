# EXT-PROFILE-01 · Separate package admission and restoration

## Setup

Prepare a disposable managed client profile and a copy of the [synthetic extension](fixtures/synthetic-notes/). Record the profile's enabled packages, active skill identities, and applicable permissions before making changes. Use the same public bundle and Core API version throughout the case.

## Checks

1. Inspect the package's source, license, skill contracts, and complete runtime directory. Derive a SHA-256 pin for the reviewed snapshot. For the Git case, pin the resolved full commit from the local extension checkout and record the tag as a label.
2. Run the preflight against the approved project grant and the observed active catalog. An unchanged package is eligible for attachment.
3. Test a changed commit under the same tag, a changed SHA-256, an incompatible Core API, and a duplicate skill name. Admission reports the corresponding failure before candidate activation.
4. In the isolated client only, attach the approved separate package, observe one active instance of the synthetic skill, and invoke it to obtain `SYNTHETIC-NOTE-73`. Record the observed skill and package identity.
5. Detach the extension and restore the original settings. Compare the resulting package and skill inventory with the initial record. The clean public profile still offers Core, Science, and Engineering. Capture client evidence for the synthetic skill's absence.
6. Build a public bundle while the separate fixture is available. Verify the public inventory and payload omit the extension, marker, source, and profile references.

The local preflight and public bundle can be checked without a client. Record BLOCKED for the attachment and restoration criteria when the isolated client or authoritative observations are unavailable.
