# Assemble and test A5 Gain

Use [the board view](Top.png) with the USB and Mini-DIN openings at the top. Allow access to both plugs. The 90 × 73 mm board has four M3 clearance holes at (4,4), (86,4), (4,69) and (86,69) mm from upper left. Use an insulating enclosure and nylon mounting hardware. At H2, beside the Mini-DIN, the nearest J2 shell pad starts about 3.5 mm from the mounting hole center. Use a head or washer up to 6 mm in diameter there and check clearance before tightening.

## Order the PCB

Upload [A5-Gain-Gerbers.zip](../order/A5-Gain-Gerbers.zip) intact. Specify 90 × 73 mm, two layers, FR4, 1.6 mm, 1 oz copper, green solder mask and a white front legend. Confirm lead-free HASL is suitable for the 0.5 mm pitch at U1.

Select top-side Economic assembly at JLCPCB. Add the [assembly BOM](../order/A5-Gain-BOM.csv) and [placement file](../order/A5-Gain-CPL.csv). Check for 24 BOM lines and 43 placements per board, including two HR228434 transformers. The placement file uses the upper-left origin in millimeters with positive X to the right and negative Y down. Compare the preview with the [board view](Top.png) and [schematic](Circuit.pdf). Check orientation and resolve unmatched parts before approval.

The revised BOM moves C3 out of the 1 µF group. Use [Samsung C19702](https://jlcpcb.com/partdetail/C19702) at C3 per the pin 37 table in the [C-Media application notes, page 25](https://www.cmedia.com.tw/storage/upload/sync_file/E07-0020%20HS-100B_CM108B_CM119B_Application%20Notes_v1.%2050.pdf#page=25). If updating an existing quote, replace the BOM and confirm that C3 appears exactly once. The Gerbers and placement coordinates are unchanged.

The [five-board loose parts order](../order/A5-LCSC-5.csv) is for the builder. See [sourcing](sourcing.md) for the parts per board.

## Check the JLCPCB placement preview

With USB-B and Mini-DIN at the top, check the marks and leads against the pads. The supplied CPL already includes the rotations below for these JLCPCB parts. **Do not rotate them a second time** if the preview already matches. A draft corrected by hand needs no new upload.

| Part | JLCPCB ID | CPL angle | Expected top view |
|---|---|---:|---|
| U1 CM108B | C371347 | 270° | Pin 1 at the upper-left triangle. A square package can fit the pads in the wrong orientation. |
| U2 MCP6002 | C7377 | 270° | Pin 1 upper left, four leads on each side. |
| U3 LTV-817S | C109227 | 270° | Pin 1 by the printed 1 at upper left, two leads on each side. |
| Q1 MMBT3904 | C20526 | 180° | Two leads on the left, one on the right. |

[JLCPCB uses positive counterclockwise angles](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly). These corrections account for the library orientations seen in the A5 Gain preview. Check again after any part substitution or library change. For another assembler, verify its rotation convention before use.

## Factory inspection

| Check | Expected |
|---|---|
| ICs and LEDs | U1 pin 1 upper left. D3 and D4 cathodes left. Q1 single lead to right. U3 pin 1 upper left. |
| Transformers | T1 RX and T2 TX each have a dot at upper left on the USB side. The top row is pins 1 and 6. The bottom row is 3 and 4. Windings are vertical pairs. |
| Capacitors | C3 at U1 pin 37 uses 10 µF in 0603 (C19702). C13 uses 10 µF in 0805 (C15850). |
| Amplifier | R19 absent. U2 pin 1 upper left. C10 through C12 and R3 through R6 fitted. Start with JP2 closed. |

**Why are the R19 pads empty?** The same board once supported a build without the amplifier. A 0 Ω link at R19 could bypass it and feed the transmit path directly from the CM108B. A5 Gain uses U2 instead. Fitting R19 would tie the CM108B output (U1 pin 30) to the amplifier output (U2 pin 1). Leave both pads bare, even if the legend says “R19 OR U2”. The BOM, placement file and paste stencil all omit R19.

Check U1 solder joints for bridges. Confirm the side of each isolation component that belongs to G or RG. This audio interface is for low-voltage radio equipment only. It is not a safety barrier for hazardous voltages.

## Through-hole parts

1. Dry fit one complete board before soldering the batch. Fit J1 and J2 with their openings facing the same edge. Solder both USB shield stakes and all three Mini-DIN shell tabs. USB shell is G. Mini-DIN tabs have no PCB ground connection. Do not bond the shells through a conductive case.
2. Fit the BOCHEN 3296W-1-103 trimmers at RV1 and RV2. The component library shows 2.50 mm inline spacing and the board has 2.54 mm pitch, 0.8 mm holes. Center the wiper lead and confirm free fit before soldering. Measure the wiper to the grounded end at the right-hand pad and start near zero ohms. RV1 adjusts RX and RV2 adjusts TX.
3. Cut the 40-position strip at the plastic grooves. Use three 2-pin sections for JP1, JP2 and JP4 plus one 3-pin section for JP3 per board. Fit the shorter tails into the PCB. Use 2.54 mm shunts.
4. JP1 closed connects the RX winding return to RG for common-return receivers. For a floating speaker pair, remove JP1, use the two separate J3 pads with external attenuation as needed, and leave the normal RX contact unused. Verify the actual source levels. Never ground a bridged speaker output.
5. JP2 closed gives unity voltage gain. Opening it allows about 2× AC gain subject to available headroom. Leave JP3 open until radio audio requirements are known. Use one shunt on JP3, pins 1–2 for data level or 2–3 for the attenuated mic path. JP4 stays open until PTT is checked. J4 bypasses JP4 and should be left empty.
6. J3, J4 and J5 need no headers for the standard kit. J5 duplicates the first six J2 contacts for alternate wiring. Use one radio connection at a time. Verify contact numbers by continuity on the actual jack and cable before connecting a radio.

| J2 / J5 | Function |
|---|---|
| 1 | TX audio to radio |
| 2 | Radio common RG |
| 3 | Active-low optocoupler PTT |
| 4 | Unused |
| 5 | RX audio into interface |
| 6 | Unused |

This interface is for analog packet audio. Confirm radio-specific pin assignments, signal levels, PTT sink current and voltage. A matching connector does not establish compatibility.

## Radio cable

TK-790 example only. The external cable needs a male six-pin Mini-DIN and a male DB25 at the radio. Trust the stamped contact numbers on the actual parts. The solder side mirrors the mating face. This is a four-signal 1200-baud interface. Do not assume every six-pin accessory or PS/2 cable is compatible. Confirm AI1 is programmed for active-low External PTT, save the previous radio configuration, and set a short transmit timeout. See the [Kenwood service manual](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf).

| J2 / Mini-DIN contact | TK-790 DB25 male | Signal |
|---|---|---|
| 1 | 13 | TX audio |
| 2 | 7 | Radio common |
| 3 | 2 | AI1, program External PTT active low |
| 4 | Open | Unused |
| 5 | 17 | AFO receive audio |
| 6 | Open | Unused |

- JP1 closed for TK-790, connects the isolated RX winding return to radio common.
- JP2 closed for unity TX gain, open for approximately double AC gain. Start closed.
- JP3 pins 1–2 for DATA, 2–3 for MIC (about 40 dB pad unloaded). Leave open until the radio input is confirmed. Factory Kenwood DATA has R641 fitted and R640 absent. Reversed configuration uses mic level. Do not feed data level into a mic-level input.
- JP4 open inhibits USB keying. Install last after checking keying off-radio.
- TH-9800 option requires a different harness. Remove JP1. Connect both floating speaker wires separately via J3 pins 1 and 2 with appropriate external attenuation, leaving contact 5 of J2 and J5 unused. Never ground either speaker output. The normal six-pin socket alone does not carry this separate return. Verify exact radio mic/PTT pinout and levels before connecting. This harness has not been validated.

## Commissioning checklist

Record the results in the [test log](test.md).

- [ ] With cables removed, confirm no USB supply short and no DC continuity between G and RG. Repeat after fitting the case and cabling. Check winding continuity and verify the isolation gap is clean.
- [ ] Power off-radio from current-limited USB with JP4 removed. Check 5 V, C2 near 3.3 V and C1 near 1.8 V. U2 output should bias near half its supply.
- [ ] Verify audio capture, playback and HID on the intended host, including cold start and reconnect. Set the ALSA card and licensed callsign in a copy of [tk790.conf](tk790.conf). Leave automatic transmissions disabled. Turn off mic boost, automatic gain and loopback. Confirm reception of known-good packets before enabling PTT.
- [ ] Off-radio, test the PTT path with an isolated 3 V battery, negative to J5 pin 2 and positive via 10 kΩ to J5 pin 3. Fit JP4 for the test. Check high idle and near zero keyed. Verify clean release on unkey and disconnect, no startup keying and inhibition when JP4 is removed. Remove the test circuit. Verify under the intended radio's actual load before use.
- [ ] Measure 1200 and 2200 Hz levels through both transformers into representative loads. Compare tone balance, hum and clipping. Confirm adequate drive at unity gain and open JP2 only if needed. Leave R19 open.
- [ ] For a TK-790, check its exact split, DB25 wiring, programmable active-low input and frequency lock independently. 144.390 MHz is below the K split's factory range. Use a rated 50 Ω dummy load, low transmit power and a short timeout. Verify deviation, spectral performance, release and decode from an independent receiver before antenna use.
- [ ] Record supplier IDs, batch, firmware, radio, settings and results for two assemblies before ordering more.
