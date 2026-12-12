# VultureLab Challenge 002: The Quiet Upload

**Level 2 / Network forensics + timeline reconstruction / About 30-50 minutes**

A service-desk handoff may have been sent to an external collection service during
the late shift. There are several devices and ordinary background connections in
the same window. Work out what actually happened using the supplied evidence.

## Your mission

1. Identify the internal IPv4 address, hostname, and MAC address of the device that
   sent the handoff. Explain how you established the hostname at the time of the transfer.
2. Identify the destination domain, IPv4 address, TCP port, and application request
   method/path used for the handoff transfer.
3. Recover the original document's filename and contents, including the complete
   verification token in the format `VULTURE{...}`.
4. Give the transfer time in UTC, to the nearest second, and a short timeline of
   the relevant events. Cite packet numbers and log/lease record IDs where useful.
5. Explain whether the receiver acknowledged accepting the handoff. Distinguish
   observations from assumptions, and state anything the evidence cannot establish.

**Optional bonus:** recover the receiver's receipt ID and independently check its
reported SHA-256 against the recovered document.

## Begin

- Read [CASE_NOTES.txt](CASE_NOTES.txt), then investigate `evidence/`.
- Wireshark and a text editor are enough to begin. Use any research or other tools you like.
- Preserve the supplied files and investigate working copies.
- All evidence is synthetic and inert. Analyze the provided capture offline; no live
  connections, capture permissions, VM, or software execution from the evidence are needed.
- The provided hashes apply to the original evidence, not to files you recover or edit.

Optional [hints](HINTS.md) are available one at a time. There is no answer key in the learner pack.

## Submit your findings

Use [SUBMISSION_TEMPLATE.md](SUBMISSION_TEMPLATE.md), or send equivalent findings
privately to your facilitator. Include evidence and reasoning as well as the token.
Partial findings are welcome; there is no timer.
