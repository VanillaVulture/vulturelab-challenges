# Challenge 001 - Optional hints

Open one hint, return to the evidence, and try again before revealing another.
These hints are grouped by the part of the investigation where you are stuck.

## Opening the handoff

<details>
<summary>Hint 1 - A useful question</summary>

What makes a file a particular type: its name, or its contents?

</details>

<details>
<summary>Hint 2 - A place to inspect</summary>

Look at the opening bytes and research their file signature. Your operating system
may be choosing an application based on the extension rather than those bytes.

</details>

## Recovering the contents

<details>
<summary>Hint 1 - Reuse a technique</summary>

A correctly named file can still have damaged identifying bytes. Inspect its beginning
and compare it with the signature expected for that type.

</details>

<details>
<summary>Hint 2 - Make the smallest repair</summary>

Compare the signature byte by byte against a known-good example or a reference.
Distinguish replacing an incorrect byte from inserting a missing one. Work on a copy.

</details>

## Finding the relevant event

<details>
<summary>Hint 1 - Follow the object</summary>

The acquisition notes identify the original host, full path, and tracking ID.
Matching a basename alone can connect you to a different file.

</details>

<details>
<summary>Hint 2 - Match the requested operation</summary>

The question asks when the file successfully entered the outbox. Check the destination
path, action, and result. A related rename or denied operation does not establish arrival.

</details>

## Optional bonus

<details>
<summary>Hint 1 - More than visible content</summary>

An image can carry information that is not drawn into its pixels.

</details>

<details>
<summary>Hint 2 - Extra file information</summary>

Inspect the recovered file's metadata or embedded text fields for an export tracking label.

</details>
