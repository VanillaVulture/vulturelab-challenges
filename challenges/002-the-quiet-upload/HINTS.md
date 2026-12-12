# Challenge 002 - Optional hints

Reveal one hint at a time, then return to the evidence before revealing another.

## Finding the relevant conversation

<details>
<summary>Hint 1 - Activity has a direction</summary>

A large download is not the same thing as an upload. Look at what clients send,
what servers return, and what each conversation is doing.

</details>

<details>
<summary>Hint 2 - Inspect the application data</summary>

The capture includes HTTP. The method, path, headers, and body can help you distinguish
ordinary requests from one that carries a document.

</details>

<details>
<summary>Hint 3 - Reassemble before reading</summary>

One application message may span several packets. Wireshark's Follow TCP Stream
view can reconstruct a conversation for you. Inspect both directions separately.

</details>

## Recovering the document

<details>
<summary>Hint 1 - Listen to the field names</summary>

The transfer describes the representation of the attached content. Encoding data
for transport is different from encrypting it.

</details>

<details>
<summary>Hint 2 - Choose the right data</summary>

Decode the document's Base64 data field. The surrounding JSON and HTTP headers are
transport information and should not be included in the recovered document's bytes.

</details>

## Attributing the device and time

<details>
<summary>Hint 1 - Addresses can be reassigned</summary>

Find the sender's address in the relevant network conversation. Then choose the
lease that was active when that conversation happened.

</details>

<details>
<summary>Hint 2 - Normalize the clocks</summary>

A time with a -06:00 offset is six hours behind UTC. Match source address, source
port, destination, and time across records; hostname or IP matching alone is not enough.

</details>

## Receiver acceptance

<details>
<summary>Hint 1 - Permission is not completion</summary>

The gateway can permit an attempt without knowing whether the receiving application
accepted its contents. Inspect the corresponding application response.

</details>

## Optional bonus

<details>
<summary>Hint 1 - Compare the same bytes</summary>

Look for a receipt and a digest in the receiver's reply. Calculate a SHA-256 over
the recovered document itself and compare it with the reported value.

</details>

<details>
<summary>Hint 2 - Small changes matter</summary>

An extra newline, a changed line ending, or saving the Base64 text instead of its
decoded bytes will change a file's hash. Recover the original bytes before hashing.

</details>
