# Build and test A5 Gain

[Board view](Top.png) · [Schematic](Circuit.pdf) · [Parts and cables](sourcing.md) · [Dire Wolf example](tk790.conf)

## Order and inspect

Upload the [Gerbers ZIP](../order/A5-Gain-Gerbers.zip) intact. Use 90 × 73 mm, two-layer FR-4, 1.6 mm thickness, 1 oz copper and lead-free HASL. Confirm the shop supports U1’s 0.5 mm pitch.

For JLCPCB Economic assembly, select the top side and upload the [BOM](../order/A5-Gain-BOM.csv) and [CPL](../order/A5-Gain-CPL.csv). Expect 24 part types and 43 placements. Check the preview with both sockets at the top. **The CPL already includes the rotations below.** Verify them again if you change parts or assemblers.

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

## Hand assembly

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

## Radio cable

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

## First power and testing

- [ ] With cables removed, check for a USB supply short, winding continuity and no DC continuity between G and RG. Recheck isolation after mounting and cabling.
- [ ] Disconnect the radio and remove JP4. Use current-limited USB power. Check 5 V, C1 near 1.8 V, C2 near 3.3 V and C3 pad 1 near 3.6 V relative to G. U2 output should sit near half its supply.
- [ ] Confirm USB audio capture, playback and CM108B HID after startup and reconnect. Set the ALSA card and your callsign in a copy of [tk790.conf](tk790.conf). Disable mic boost, automatic gain and loopback. Decode known packets before enabling transmit.
- [ ] Test PTT off-radio. Connect an isolated 3 V battery’s negative terminal to J5 pin 2 and positive through 10 kΩ to pin 3. Fit JP4. Pin 3 should be high at idle and near zero when keyed. Verify release on unkey and USB disconnect, no startup keying and no keying with JP4 removed. Remove the battery circuit.
- [ ] Check both audio paths at 1200 and 2200 Hz under representative loads. Adjust for clean tones without clipping or hum. Verify PTT under the intended radio load.
- [ ] Verify the radio’s frequency range and lock. **144.390 MHz is below the TK-790 K split’s 148 MHz lower limit.** Use a rated 50 Ω dummy load, low power and a short timeout. Check deviation, spurious output, PTT release and independent decode before antenna use.
- [ ] Record the radio, jumper settings and results. Repeat on a second board before ordering a larger batch.
