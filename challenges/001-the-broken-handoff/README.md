# VultureLab Challenge 001: The Broken Handoff

**Level 1 / File forensics + event-log analysis / About 20-40 minutes**

The next shift cannot open a handoff recovered from a service-desk workstation.
The ticket calls it a photo. Recover what is there and trace the file's journey
using the supplied evidence.

## Your mission

1. Determine what the recovered handoff actually contains, and recover its readable contents.
2. Recover the complete verification token in the format `VULTURE{...}`.
3. Identify the account, workstation, and exact UTC timestamp of the successful
   event that placed this specific file in the outbox. Cite the event ID and explain
   how you matched it to the acquired file.
4. Explain why the ordinary opening attempts failed, including any changes you made.
   Be precise about the affected file and bytes where relevant.

**Optional bonus:** recover the batch reference carried by the recovered content,
even though it is not shown in its visible layout.

## Begin

- Read [CASE_NOTES.txt](CASE_NOTES.txt), then investigate `evidence/`.
- Preserve the supplied evidence and make changes to working copies.
- Use any tools and internet research you like. No VM or live target is needed.
- Everything supplied is synthetic, inert evidence; nothing needs to be executed.
- The hashes in [SHA256SUMS.txt](SHA256SUMS.txt) apply to the original evidence.

If you get stuck, open [HINTS.md](HINTS.md) and reveal one hint at a time.
There is no walkthrough or answer key in the learner pack.

## Submit your findings

Use [SUBMISSION_TEMPLATE.md](SUBMISSION_TEMPLATE.md), or send equivalent notes
privately to your facilitator. Include the token, account/host/time finding, supporting
evidence, and a short explanation of your recovery process. Partial findings are welcome.

There is no timer. Compare approaches with friends after everyone has investigated.
