# KI5QHC Radio Interface · A5 Gain

**1200-baud APRS and packet radio over USB.** Connect a computer or Raspberry Pi to a radio with isolated audio, adjustable levels and push-to-talk. Use [Dire Wolf](https://github.com/wb2osz/direwolf) as the software TNC.

**Prototype awaiting bench tests.** Test one board before finishing the batch. Fit U2, leave R19 empty and keep JP4 open until you test PTT off-radio.

## Order files

| Step | Download |
|---|---|
| 1. Fabricate the PCB | [Gerbers ZIP](order/A5-Gain-Gerbers.zip) |
| 2. Assemble the top side | [BOM](order/A5-Gain-BOM.csv) and [placement file](order/A5-Gain-CPL.csv) |
| 3. Buy the hand-soldered parts | [LCSC import for five boards](order/A5-LCSC-5.csv) |

**[Download the complete KiCad source](A5-Gain-Source.zip)** and open `hardware/Radio.kicad_pro` after extracting it. The ZIP also includes the schematic PDF, footprints, build guides, Dire Wolf configuration, verification tools and licenses.

![A5 Gain component side with USB-B on the left and Mini-DIN on the right](docs/Top.png)

## Build guide

<details>
<summary><strong>Parts, cables and optional affiliate links</strong></summary>

Order directly from [JLCPCB](https://jlcpcb.com/) or use the [optional JLCPCB referral](https://jlcpcb.com/?from=XQKWOSGPEHUX). KI5QHC may earn coupons on a new customer’s first order. If using another assembler, verify the part numbers and rotation convention.

### Parts to solder by hand

The [LCSC import](order/A5-LCSC-5.csv) covers five boards, including pack minimums. Check current prices and availability. For substitutes, compare the footprints in the source ZIP with the seller’s drawings, especially the two USB shield stakes and three Mini-DIN tabs.

**Amazon links are paid links.** As an Amazon Associate I earn from qualifying purchases.

| Part | Per board | Buy for 5 | LCSC | Amazon US search |
|---|---:|---:|---|---|
| J1 · USB-B, BF 90 | 1 | 5 | [C456014](https://www.lcsc.com/product-detail/C456014.html) | [USB-B socket](https://www.amazon.com/s?k=USB+2.0+type+B+female+right+angle+4+pin+PCB+through+hole+socket&tag=ki5qhc00-20) |
| J2 · Mini-DIN 6, DS1093-01-PN60 | 1 | 5 | [C77848](https://www.lcsc.com/product-detail/C77848.html) | [6-pin Mini-DIN socket](https://www.amazon.com/s?k=6+pin+mini+DIN+female+right+angle+PCB+mount+shielded+socket&tag=ki5qhc00-20) |
| RV1, RV2 · 10 kΩ, 3296W-1-103 | 2 | 10 | [C118954](https://www.lcsc.com/product-detail/C118954.html) | [10 kΩ trimmers](https://www.amazon.com/s?k=3296W-1-103+10K+multi+turn+trimmer+top+adjust&tag=ki5qhc00-20) |
| JP1–JP4 · 40-pin header strip | 9 pins | 5 | [C2977586](https://www.lcsc.com/product-detail/C2977586.html) | [Breakaway headers](https://www.amazon.com/s?k=2.54mm+40+pin+single+row+straight+male+breakaway+header&tag=ki5qhc00-20) |
| Jumper caps, M254D-02-065-B | 4 | 50 | [C2998928](https://www.lcsc.com/product-detail/C2998928.html) | [Jumper caps](https://www.amazon.com/s?k=2.54mm+2+pin+jumper+caps+shunts&tag=ki5qhc00-20) |

Use right-angle sockets and top-adjust trimmers. Headers and shunts are 2.54 mm pitch. Cut three two-pin sections and one three-pin section per board.

### Cables and tools

Supply your own cables. Reuse a USB-B printer data cable or choose [USB-A to USB-B](https://www.amazon.com/s?k=USB+A+to+USB+B+printer+data+cable&tag=ki5qhc00-20) or [USB-C to USB-B](https://www.amazon.com/s?k=USB+C+to+USB+B+printer+data+cable&tag=ki5qhc00-20). Check the radio pinout below before making a harness.

For assembly, use a [temperature-controlled soldering iron](https://www.amazon.com/s?k=temperature+controlled+soldering+iron&tag=ki5qhc00-20), solder, flux, cutters and a [multimeter with continuity mode](https://www.amazon.com/s?k=digital+multimeter+continuity+buzzer&tag=ki5qhc00-20). Check fit with both plugs attached before buying an [insulating project box](https://www.amazon.com/s?k=ABS+electronics+project+box&tag=ki5qhc00-20).

</details>

<details>
<summary><strong>PCB settings, placement checks and jumpers</strong></summary>

### Order and inspect

Upload the [Gerbers ZIP](order/A5-Gain-Gerbers.zip) intact. Use 90 × 73 mm, two-layer FR-4, 1.6 mm thickness, 1 oz copper and lead-free HASL. Confirm the shop supports U1’s 0.5 mm pitch.

For JLCPCB Economic assembly, select the top side and upload the [BOM](order/A5-Gain-BOM.csv) and [CPL](order/A5-Gain-CPL.csv). Expect 24 part types and 43 placements. Check the preview with both sockets at the top. **The CPL already includes the rotations below.** Verify them again if you change parts or assemblers.

| Part | CPL | Top view |
|---|---:|---|
| U1 CM108B | 270° | Pin 1 at the upper-left triangle |
| U2 MCP6002 | 270° | Pin 1 upper left, four leads per side |
| U3 LTV-817S | 270° | Pin 1 upper left, two leads per side |
| Q1 MMBT3904 | 180° | Two leads on the left, one on the right |

- **Fit U2 and leave R19 bare.** Bridging R19 connects two outputs, U1 pin 30 and U2 pin 1.
- Confirm C3 is 10 µF, 0603 (C19702) and C13 is 10 µF, 0805 (C15850).
- Check D3 and D4 cathodes face left. Both HR228434 transformers have their dots at the upper left and winding pairs running vertically.
- Inspect U1 for solder bridges and the gap between USB ground (G) and radio common (RG) for debris. Isolation is for low-voltage radio signals only.

### Hand assembly

Dry-fit one board before soldering a batch.

1. Face J1 and J2 toward the same edge. Solder both USB shield stakes and all three Mini-DIN tabs. The USB shell connects to G. Keep the Mini-DIN shell isolated from it.
2. Fit the 10 kΩ trimmers at RV1 (RX) and RV2 (TX). Check that the center wiper lead fits freely. Start with the resistance from the wiper to the right-hand ground pad near zero.
3. Cut the 2.54 mm header into three pairs and one triple. Solder the short ends into JP1–JP4. Leave J3, J4 and J5 empty for standard wiring. **J4 bypasses the PTT interlock.**
4. Use an insulating case and nylon M3 hardware. At H2, keep the screw head or washer at most 6 mm wide to clear J2. Check plug clearance before tightening.

| Jumper | Start | Function |
|---|---|---|
| JP1 | Closed for common-return RX | Connects RX return to RG. Open for a floating speaker pair. |
| JP2 | Closed | Unity TX gain. Open for about 2× AC gain if needed. |
| JP3 | Open | Fit one shunt after checking the radio input. 1–2 selects DATA, 2–3 selects MIC (about 40 dB attenuation unloaded). |
| JP4 | Open | Enables USB keying when fitted. Install last after the off-radio test. |

</details>

<details>
<summary><strong>Radio wiring and TK-790 pinout</strong></summary>

J2 is a six-pin Mini-DIN. J5 duplicates its contacts. Use one connection at a time. Verify contact numbers by continuity, since the solder side mirrors the mating face. Check the radio’s audio levels, PTT voltage and sink current before connecting.

| J2 or J5 | Signal | TK-790 DB25 example |
|---|---|---|
| 1 | TX audio to radio | 13 |
| 2 | Radio common (RG) | 7 |
| 3 | Active-low PTT | 2 (AI1) |
| 5 | RX audio from radio | 17 (AFO) |
| 4, 6 | Unused | Leave open |

**Kenwood TK-790.** Use male plugs at both ends. Back up the radio configuration, program AI1 for active-low External PTT and set a short transmit timeout. Close JP1. Check the [service manual](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf) and the actual board before setting JP3. R641 fitted and R640 absent selects DATA. The reverse selects MIC. Never feed data level into a mic input.

**Floating speaker outputs, including the proposed TH-9800 harness.** Open JP1. Use both J3 pins for the two speaker wires with appropriate external attenuation. Leave J2 and J5 pin 5 unused. Never ground either speaker wire. Verify the radio’s mic and PTT wiring separately. This harness is untested.

</details>

<details>
<summary><strong>First power and testing</strong></summary>

- [ ] With cables removed, check for a USB supply short, winding continuity and no DC continuity between G and RG. Recheck isolation after mounting and cabling.
- [ ] Disconnect the radio and remove JP4. Use current-limited USB power. Check 5 V, C1 near 1.8 V, C2 near 3.3 V and C3 pad 1 near 3.6 V relative to G. U2 output should sit near half its supply.
- [ ] Confirm USB audio capture, playback and CM108B HID after startup and reconnect. Set the ALSA card and your callsign in a copy of `docs/tk790.conf` from the source ZIP. Disable mic boost, automatic gain and loopback. Decode known packets before enabling transmit.
- [ ] Test PTT off-radio. Connect an isolated 3 V battery’s negative terminal to J5 pin 2 and positive through 10 kΩ to pin 3. Fit JP4. Pin 3 should be high at idle and near zero when keyed. Verify release on unkey and USB disconnect, no startup keying and no keying with JP4 removed. Remove the battery circuit.
- [ ] Check both audio paths at 1200 and 2200 Hz under representative loads. Adjust for clean tones without clipping or hum. Verify PTT under the intended radio load.
- [ ] Verify the radio’s frequency range and lock. **144.390 MHz is below the TK-790 K split’s 148 MHz lower limit.** Use a rated 50 Ω dummy load, low power and a short timeout. Check deviation, spurious output, PTT release and independent decode before antenna use.
- [ ] Record the radio, jumper settings and results. Repeat on a second board before ordering a larger batch.

</details>

## Open source

You can build, modify and sell A5 Gain under the following share-alike licenses. Keep the notices and provide the matching source when distributing hardware.

[Hardware · CERN-OHL-S-2.0](https://spdx.org/licenses/CERN-OHL-S-2.0.html) · [Software · GPL-3.0-or-later](https://spdx.org/licenses/GPL-3.0-or-later.html) · [Documentation · CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Copyright 2026 KI5QHC contributors. See `LICENSE.md` in the [source ZIP](A5-Gain-Source.zip) for full notices, third-party credits and license texts.
