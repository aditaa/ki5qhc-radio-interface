# KI5QHC Radio Interface · A5 Gain

**1200-baud APRS and packet radio** over one USB cable. A5 Gain provides isolated audio and push-to-talk (PTT) for a PC or Raspberry Pi running [Dire Wolf](https://github.com/wb2osz/direwolf).

**Prototype awaiting bench tests.** Fit U2, leave R19 empty and keep JP4 (PTT EN) open until the off-radio test.

## Order files

On GitHub, choose **Code → Download ZIP**. Extract the project and open `order/`. Leave the Gerbers ZIP intact.

**[Order at JLCPCB (referral)](https://jlcpcb.com/?from=XQKWOSGPEHUX)** · KI5QHC may earn coupons when new customers sign up and place their first order. [Visit JLCPCB without a referral](https://jlcpcb.com/).

| Step | Files | Check |
|---|---|---|
| PCB | [Gerbers](order/A5-Gain-Gerbers.zip) | 90 × 73 mm, two layers |
| JLCPCB Economic assembly | [BOM](order/A5-Gain-BOM.csv) and [CPL](order/A5-Gain-CPL.csv) | Top only, 24 part types, 43 placements per board |
| Hand assembly | [Amazon parts list (paid links)](#build-guide) or [LCSC import](order/A5-LCSC-5.csv) | Five part types · LCSC file covers five boards |

**[KiCad source ZIP](A5-Gain-Source.zip)** · Open `hardware/Radio.kicad_pro` after extraction. See `docs/` for the schematic and Dire Wolf example, `tools/` for rebuild instructions.

## Build guide

<details>
<summary><strong>Amazon parts for hand assembly, cables and tools (paid links)</strong></summary>

**Amazon US searches · paid links.** As an Amazon Associate I earn from qualifying purchases.

For a board with the surface-mount parts installed, you only need the five rows below. Check the seller’s drawings before ordering. Both sockets mount at right angles. J1 needs two shield stakes 12.04 mm apart. J2 needs three shell tabs with the outer pair 13.7 mm apart.

| Location | Amazon US search | Reference part | 1 board | 5 boards | LCSC |
| --- | --- | --- | --- | --- | --- |
| J1 | [USB-B socket](https://www.amazon.com/s?k=USB+2.0+type+B+female+right+angle+4+pin+PCB+through+hole+socket&tag=ki5qhc00-20) | BF 90 | 1 | 5 | [C456014](https://www.lcsc.com/product-detail/C456014.html) |
| J2 | [6-pin Mini-DIN socket](https://www.amazon.com/s?k=6+pin+Mini+DIN+female+right+angle+PCB+mount+shielded+socket+PS2&tag=ki5qhc00-20) | DS1093-01-PN60 | 1 | 5 | [C77848](https://www.lcsc.com/product-detail/C77848.html) |
| RV1, RV2 | [10 kΩ trimmer](https://www.amazon.com/s?k=3296W-1-103+10K+multi+turn+trimmer+top+adjust&tag=ki5qhc00-20) | 3296W-1-103 | 2 | 10 | [C118954](https://www.lcsc.com/product-detail/C118954.html) |
| JP1–JP4 | [40-pin breakaway header](https://www.amazon.com/s?k=2.54mm+40+pin+single+row+straight+male+breakaway+header&tag=ki5qhc00-20) | 2.54 mm straight male | 9 pins | 2 strips | [C2977586](https://www.lcsc.com/product-detail/C2977586.html) |
| JP1–JP4 | [2-pin jumper cap](https://www.amazon.com/s?k=2.54mm+2+pin+jumper+caps+shunts&tag=ki5qhc00-20) | M254D-02-065-B | 4 | 20 | [C2998928](https://www.lcsc.com/product-detail/C2998928.html) |

Quantities above cover the build. Two 40-pin strips supply the 45 pins needed for five boards. The [LCSC import](order/A5-LCSC-5.csv) includes extra strips and caps for pack minimums.

### Cables, tools and mounting

- Reuse a printer data cable or choose [USB-A to USB-B](https://www.amazon.com/s?k=USB+A+to+USB+B+printer+data+cable&tag=ki5qhc00-20) or [USB-C to USB-B](https://www.amazon.com/s?k=USB+C+to+USB+B+printer+data+cable&tag=ki5qhc00-20).
- For the TK-790 harness, use a [6-pin Mini-DIN male plug](https://www.amazon.com/s?k=6+pin+mini+DIN+male+plug+solder+connector+hood&tag=ki5qhc00-20), [DB25 male plug and hood](https://www.amazon.com/s?k=DB25+male+solder+cup+connector+with+hood&tag=ki5qhc00-20) and [shielded cable](https://www.amazon.com/s?k=4+conductor+shielded+stranded+audio+cable&tag=ki5qhc00-20). Check the pinout below.
- For assembly, use a [soldering iron](https://www.amazon.com/s?k=temperature+controlled+soldering+iron&tag=ki5qhc00-20), [electronics solder](https://www.amazon.com/s?k=electronics+solder+wire+rosin+core&tag=ki5qhc00-20), [flux](https://www.amazon.com/s?k=electronics+soldering+flux+pen&tag=ki5qhc00-20), [flush cutters](https://www.amazon.com/s?k=electronics+flush+cutters&tag=ki5qhc00-20) and a [multimeter](https://www.amazon.com/s?k=digital+multimeter+continuity+buzzer&tag=ki5qhc00-20).
- Allow room for both plugs in an [insulating enclosure](https://www.amazon.com/s?k=ABS+electronics+project+box&tag=ki5qhc00-20). Use [M3 nylon hardware](https://www.amazon.com/s?k=M3+nylon+standoffs+screws+nuts+kit&tag=ki5qhc00-20).

</details>

<details>
<summary><strong>Optional Amazon searches for all 24 surface-mount parts (paid links)</strong></summary>

**Amazon US searches · paid links.** As an Amazon Associate I earn from qualifying purchases.

Skip this list if you order assembled boards. These searches are for repairs or self-assembly. Match the manufacturer part number, package and ratings before buying. Search results can include incompatible parts. Leave R19 empty.

| Location | Per board | Amazon US search | Manufacturer part number |
| --- | --- | --- | --- |
| U1 | 1 | [USB audio · LQFP-48](https://www.amazon.com/s?k=CM108B+LQFP+48+USB+audio+IC&tag=ki5qhc00-20) | CM108B |
| D1, D2 | 2 | [ESD diode · SOD-323](https://www.amazon.com/s?k=H5VSD3B+SOD-323+TVS+diode&tag=ki5qhc00-20) | H5VSD3B |
| C1, C7, C8, C15, C10 | 5 | [1 µF · 0603](https://www.amazon.com/s?k=1uF+0603+SMD+ceramic+capacitor+50V&tag=ki5qhc00-20) | CL10A105KB8NNNC |
| C3 | 1 | [10 µF · 0603](https://www.amazon.com/s?k=10uF+0603+SMD+ceramic+capacitor+10V&tag=ki5qhc00-20) | CL10A106KP8NNNC |
| C2, C4, C5, C16, C12 | 5 | [100 nF · 0603](https://www.amazon.com/s?k=100nF+0603+SMD+ceramic+capacitor+50V&tag=ki5qhc00-20) | CC0603KRX7R9BB104 |
| C6, C9, C11, C14 | 4 | [4.7 µF · 0805](https://www.amazon.com/s?k=4.7uF+0805+SMD+ceramic+capacitor+25V&tag=ki5qhc00-20) | CL21A475KAQNNNE |
| R15, R16, R7 | 3 | [47 Ω · 0603](https://www.amazon.com/s?k=47+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF470JT5E |
| R17, R18 | 2 | [220 Ω · 0603](https://www.amazon.com/s?k=220+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF2200T5E |
| FB1 | 1 | [Ferrite bead · 0805](https://www.amazon.com/s?k=GZ2012D601TF+0805+ferrite+bead&tag=ki5qhc00-20) | GZ2012D601TF |
| T1, T2 | 2 | [Audio transformer](https://www.amazon.com/s?k=HanRun+HR228434+audio+transformer&tag=ki5qhc00-20) | HR228434 |
| U2 | 1 | [Op amp · SOIC-8](https://www.amazon.com/s?k=MCP6002T-I%2FSN+SOIC+8&tag=ki5qhc00-20) | MCP6002T-I/SN |
| R3, R4 | 2 | [100 kΩ · 0603](https://www.amazon.com/s?k=100k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF1003T5E |
| R5, R6, R8 | 3 | [10 kΩ · 0603](https://www.amazon.com/s?k=10k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF1002T5E |
| C13 | 1 | [10 µF · 0805](https://www.amazon.com/s?k=10uF+0805+SMD+ceramic+capacitor+25V&tag=ki5qhc00-20) | CL21A106KAYNNNE |
| R9 | 1 | [100 Ω · 0603](https://www.amazon.com/s?k=100+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF1000T5E |
| U3 | 1 | [Optocoupler · SMD](https://www.amazon.com/s?k=LTV-817S-TA1-C+SMD+optocoupler&tag=ki5qhc00-20) | LTV-817S-TA1-C |
| Q1 | 1 | [NPN · SOT-23](https://www.amazon.com/s?k=MMBT3904+SOT-23+NPN+transistor&tag=ki5qhc00-20) | MMBT3904(RANGE:100-300) |
| R10 | 1 | [4.7 kΩ · 0603](https://www.amazon.com/s?k=4.7k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF4701T5E |
| R11 | 1 | [47 kΩ · 0603](https://www.amazon.com/s?k=47k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF4702T5E |
| R12 | 1 | [470 Ω · 0603](https://www.amazon.com/s?k=470+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF4700T5E |
| R13 | 1 | [1 kΩ · 0603](https://www.amazon.com/s?k=1k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF1001T5E |
| R14 | 1 | [2.2 kΩ · 0603](https://www.amazon.com/s?k=2.2k+ohm+0603+SMD+resistor&tag=ki5qhc00-20) | 0603WAF2201T5E |
| D3 | 1 | [TX LED · 0805](https://www.amazon.com/s?k=NCD0805R1+0805+red+LED&tag=ki5qhc00-20) | NCD0805R1 |
| D4 | 1 | [Power LED · 0805](https://www.amazon.com/s?k=KT-0805G+0805+green+LED&tag=ki5qhc00-20) | KT-0805G |

</details>

<details>
<summary><strong>PCB settings, placement checks and jumpers</strong></summary>

### Order and inspect

Use 90 × 73 mm, two-layer FR-4, 1.6 mm thickness, 1 oz copper and lead-free HASL. Confirm the shop supports U1’s 0.5 mm pitch.

In the JLCPCB preview, put the USB and Mini-DIN footprints at the top. **The CPL already includes the rotations below.** Recheck part numbers and rotations if you change parts or assemblers.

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
3. Cut the 2.54 mm header into three pairs and one triple. Solder the short ends into JP1–JP4. Leave J3 (BTL RX), J4 (KEY/RG) and J5 empty for standard wiring. **Shorting KEY to RG keys the radio even with JP4 removed.**
4. Use an insulating case and nylon M3 hardware. At the upper-right mounting hole beside J2, keep the screw head or washer at most 6 mm wide. Check plug clearance before tightening.

| Jumper | Start | Function |
|---|---|---|
| JP1 | Closed for common-return RX | Connects RX return to RG. Open for a floating speaker pair. |
| JP2 | Closed | Unity TX gain. Open for about 2× AC gain if needed. |
| JP3 | Open | Fit one shunt after checking the radio input. DATA–TX (1–2) for data level or TX–MIC (2–3) for mic level. |
| JP4 (PTT EN) | Open | Enables USB keying. Fit only for the isolated test below, then remove until ready to transmit. |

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

**Kenwood TK-790.** Check the radio split first. 144.390 MHz is below the K split’s 148 MHz lower limit. Use male plugs at both ends. Back up the radio settings, program AI1 for active-low External PTT and set a short transmit timeout. Close JP1. Verify the [DB25 pinout](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf#page=76) and [input selection](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf#page=20). R641 alone selects DATA. R640 alone selects MIC. Never feed data level into a mic input.

**Floating speaker outputs, including the proposed TH-9800 harness.** Open JP1. Use both J3 pins for the two speaker wires with appropriate external attenuation. Leave J2 and J5 pin 5 unused. Never ground either speaker wire. Verify the radio’s mic and PTT wiring separately. This harness is untested.

</details>

<details>
<summary><strong>First power, Dire Wolf setup and PTT test</strong></summary>

**Power.** Unplug all cables. Check for a USB supply short, continuity through each winding and no DC continuity between G and RG. Repeat after mounting. Leave JP3 and JP4 open. Apply current-limited USB power. Check 5 V, C1 near 1.8 V, C2 near 3.3 V and C3 pad 1 near 3.6 V relative to G. U2 pin 1 should sit near half its supply.

**Receive on Linux or Raspberry Pi**

1. From the extracted `A5-Gain` folder, run `arecord -l` and `aplay -l` to find the USB card. Copy `docs/tk790.conf` to `rx.conf`.
2. Edit `rx.conf`. Set your callsign and `ADEVICE` (for example, `plughw:2,0` for card 2, device 0). Leave PTT disabled. Turn off mic boost, automatic gain and loopback.
3. Run `direwolf -c rx.conf`. Feed known packets into RX and raise RV1 from minimum until packets decode cleanly.

**PTT test with the radio disconnected**

1. Stop Dire Wolf. Connect an isolated 3 V battery’s negative terminal to J5 pin 2 and positive through 10 kΩ to pin 3. Fit JP4.
2. Run `cm108` on Linux to find this board’s HID path. Substitute that path in `cm108 /dev/hidrawN 3`. D3 indicates the command. Measure J5 pin 3 relative to pin 2 to confirm it alternates between high at idle and near zero when keyed.
3. Verify release on USB disconnect, no startup keying and no keying with JP4 removed. Stop the test and remove JP4 and the battery.

**Transmit.** Check both audio paths at 1200 and 2200 Hz under representative loads. Start RV2 at minimum. Set JP3 for the radio input. Use a rated 50 Ω dummy load, low power and a short timeout. Verify the actual PTT load, enable `PTT CM108` in your copy and fit JP4 last. Raise RV2 while measuring deviation. Verify frequency lock, clean tones, spurious output, release and independent decode before antenna use.

</details>

[<img src="docs/Top.png" width="480" alt="A5 Gain board viewed from above, USB-B at upper left and Mini-DIN at upper right">](docs/Top.png)

## Open source

You can build, modify and sell A5 Gain. Retain notices and share the matching source.

[Hardware · CERN-OHL-S-2.0](https://spdx.org/licenses/CERN-OHL-S-2.0.html) · [Software · GPL-3.0-or-later](https://spdx.org/licenses/GPL-3.0-or-later.html) · [Documentation · CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

© 2026 KI5QHC contributors. Full terms and credits are in the [source ZIP](A5-Gain-Source.zip) under `LICENSE.md` and `LICENSES/`.
