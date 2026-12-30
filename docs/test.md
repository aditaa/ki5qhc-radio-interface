# First-article and repeat-order record

All rows start untested. Make a dated copy for each run. Record supplier part IDs and actual jumper settings. Keep callsigns, addresses, order numbers and private channel data out of public logs.

|Test|Pass criteria|Result|
|---|---|---|
|Incoming|PCB revision A5 Gain, C3 confirmed as C19702 on the assembly record, U2 fitted, R19 open. Check USB-B shell soldering and Mini-DIN contacts, orientation, IC bridges, jumper positions and transformer winding pairs.|Pending|
|Isolation|No DC continuity between G and RG with cables detached. No short between USB 5 V and G.|Pending|
|First power|Current-limited USB, JP4 removed. Check C1, C2, D4 and U2 bias per the [build guide](build.md). Check C3 pad 1 relative to G for approximately 3.6 V at AREG36.|Pending|
|Host|USB audio capture, playback and CM108B HID recognized after cold boot and reconnection.|Pending|
|Receive|Decode known-good packets through T1. Compare against a reference receiver on the same feed.|Pending|
|Keying|Battery test first. Open on startup, key release and disconnect. JP4 removed prevents USB keying.|Pending|
|Transmit audio|Record clean 1200 and 2200 Hz levels into the test load. Verify transformer distortion and level margin at both frequencies.|Pending|
|RF|Qualified test on a rated dummy load. Verify frequency lock, deviation, spurious output and independent decode before antenna operation.|Pending|
|Repeatability|Swap in a second assembly, repeat tests and document any per-unit adjustments.|Pending|

Do not treat a working USB device, a blinking LED or an accepted frequency entry as confirmation of RF performance.
