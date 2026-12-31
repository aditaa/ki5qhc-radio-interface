# DigiDIN radio cables

[DigiDIN A5 Gain build guide](../README.md#build-guide) · [Board photo](../docs/Top.png)

[Kenwood TK-790](#kenwood-tk-790) · [TYT TH-9800](#tyt-th-9800) · [Baofeng UV-5R](#baofeng-uv-5r)

## Kenwood TK-790

Build a four-wire cable from **DigiDIN J2** to the **rear DB25 accessory socket** for 1200-baud packet. Both cable ends are male. This wiring has been checked against the design and service manual. Bench testing is pending.

### Parts for one cable

**Amazon US paid links.** As an Amazon Associate I earn from qualifying purchases.

- One [MECCANIXITY 6-pin Mini-DIN male plug (4-pack)](https://www.amazon.com/dp/B0DXV4X3YP?tag=ki5qhc00-20). Select **6 Pin**. These are loose plugs with a 5 mm cable opening. [Other six-pin plugs](https://www.amazon.com/s?k=6+pin+mini+DIN+male+plug+solder+connector+hood&tag=ki5qhc00-20) also work if they fit.
- One [DB25 male solder-cup plug with hood and strain relief](https://www.amazon.com/s?k=DB25+male+solder+cup+connector+with+hood&tag=ki5qhc00-20).
- [Four-conductor shielded stranded cable](https://www.amazon.com/s?k=4+conductor+shielded+stranded+audio+cable&tag=ki5qhc00-20) with a jacket that fits through the boot, plus [heat-shrink tubing](https://www.amazon.com/s?k=small+diameter+heat+shrink+tubing+assortment&tag=ki5qhc00-20). Use four insulated wires in addition to the shield.

### Wire the plugs

**Disconnect USB and the radio.** Remove all jumper caps. Slide the boots, sleeves and heat-shrink onto the cable before soldering.

| J2 Mini-DIN | J5 test pad | Example wire | TK-790 DB25 | Signal |
|---|---|---|---|---|
| 1 | 1 TX | White | 13 · MI/DI | Audio to radio |
| 2 | 2 RG | Black | 7 · E | Radio common |
| 3 | 3 PTT | Red | 2 · AI1 | Pull low to transmit |
| 5 | 5 RX | Green | 17 · AFO | Audio from radio |
| 4, 6 | — | None | — | Leave open |

Wire colors are examples. **Use the meter to identify the terminals.** The solder side mirrors the mating face.

1. Seat the unsoldered Mini-DIN plug in J2. Find **J5 RADIO** along the right edge of the board. No header is needed. Touch one meter probe to the hole marked **1 TX** and find the solder terminal with near-zero resistance. Mark it. Repeat for **2 RG**, **3 PTT** and **5 RX**. J5 holes 4 and 6 have no traces to J2.
2. Unplug the insert before applying heat. Solder the four wires to the marked terminals and insulate each joint. Trim and insulate the shield at this end. Keep it away from the shell and USB ground.
3. Solder the other ends to the numbered DB25 cups below. Connect the shield drain to pin 7 at the radio end only, alongside the separate RG wire. Leave every other cup empty.

```text
DB25 male · solder side facing you · wide row on top
 13 12 11 10  9  8  7  6  5  4  3  2  1
   25 24 23 22 21 20 19 18 17 16 15 14
```

### Check before connecting the radio

1. With both ends unplugged, verify the four pin pairs in the table and check for shorts between wires, unused pins and shells. Confirm the molded pin numbers. Clamp the outer jacket in each strain relief and close both plugs.
2. Plug only the Mini-DIN into the unpowered board. Check each of the four J5 pads against its DB25 pin while flexing the cable. **PTT must stay open to RG.** A short here can key the radio even with JP4 removed.
3. Check the [Kenwood DB25 pinout](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf#page=76), audio levels, PTT voltage and sink current. Back up the radio configuration, assign AI1 to active-low External PTT and set a short transmit timeout. Check the radio split before using APRS. The K split starts at 148 MHz, above 144.390 MHz.
4. Close JP1 and JP2. Leave JP3 and JP4 open. Follow the [build guide](../README.md#build-guide) for first power and the off-radio PTT test. Remove the test battery and JP4 before connecting the radio for receive.
5. Before transmitting, verify the [radio input selection](https://www.repeater-builder.com/kenwood/pdfs/tk-790-svc-man-2001.pdf#page=20). R641 alone selects DATA (JP3 pins 1–2). R640 alone selects MIC (JP3 pins 2–3). Leave JP3 open if unsure.
6. Start RV2 at minimum. Fit JP4 last for transmit testing into a rated dummy load.

## TYT TH-9800

**Prototype for the six-contact mic jack.** Use two separate leads. Connect **J2** to the front mic jack for transmit audio and PTT. The rear EXT SP jack feeds receive audio to **J3**. You can build and test the receive lead first.

> **Keep JP1 open whenever the speaker lead is attached.** The [TYT manual, page 8](https://s3.amazonaws.com/s3.image.ro/download/TH-9800_manual.pdf#page=8) describes a bridge-tied load (BTL). Both speaker wires are driven. Never connect either to mic ground, RG, USB ground, a grounded scope clip or a metal case. Unplug the speaker lead before switching back to a common-ground radio.

### TH-9800 parts

**Amazon US paid links.** As an Amazon Associate I earn from qualifying purchases.

- **Receive** · One [3.5 mm mono TS plug with insulated body](https://www.amazon.com/s?k=3.5mm+mono+TS+male+plastic+shell+solder+plug&tag=ki5qhc00-20), [two-conductor stranded wire](https://www.amazon.com/s?k=26+awg+two+conductor+stranded+insulated+wire&tag=ki5qhc00-20), two [4.7 kΩ resistors](https://www.amazon.com/s?k=4.7k+ohm+1%25+quarter+watt+metal+film+resistor&tag=ki5qhc00-20) and one [470 Ω resistor](https://www.amazon.com/s?k=470+ohm+1%25+quarter+watt+metal+film+resistor&tag=ki5qhc00-20). Use ¼ W, 1% parts. Solder the pair to J3 or fit a [two-pin 2.54 mm header and matching lead](https://www.amazon.com/s?k=2.54mm+2+pin+header+female+jumper+wire+connector&tag=ki5qhc00-20).
- **Transmit** · One [six-pin Mini-DIN plug](https://www.amazon.com/dp/B0DXV4X3YP?tag=ki5qhc00-20), one [RJ12 6P6C pigtail](https://www.amazon.com/s?k=RJ12+6P6C+male+to+bare+wire+pigtail&tag=ki5qhc00-20) and one [1 µF nonpolar film capacitor rated 25 V or higher](https://www.amazon.com/s?k=1uF+50V+polyester+film+capacitor+through+hole&tag=ki5qhc00-20). A six-wire cord cut in half makes two pigtails. Map each end separately.
- Cover each splice with [heat-shrink tubing](https://www.amazon.com/s?k=small+diameter+heat+shrink+tubing+assortment&tag=ki5qhc00-20) and strain-relieve both cables. These parts go in the harness and are extra to the board order.

### Receive lead

Disconnect USB and radio power. Remove JP1, JP3 and JP4. Close JP2. On the board, find **BTL RX** below the Mini-DIN socket. The upper square pad is J3 pin 1 (+). The lower oval pad is pin 2 (−).

```text
TH-9800 EXT SP                         DigiDIN
Tip    ────[4.7 kΩ]────┬───────────── J3.1  RXIN  (+)
                       │
                    [470 Ω]
                       │
Sleeve ────[4.7 kΩ]────┴───────────── J3.2  RXRET (−)
```

Place the 470 Ω resistor **across the pair on the J3 side** of the two series resistors. This starting network gives a 21:1 voltage reduction without a load. The transformer adds further loading. Bench levels are unverified.

1. Before attaching J3, measure about **9.87 kΩ** from tip to sleeve and **470 Ω** across the board end. Each straight path should measure **4.7 kΩ**.
2. Attach J3. With USB and radio still disconnected, check that neither speaker contact has DC continuity to RG or USB ground. J3 pin 1 shares the RX trace with pin 5 on both J2 and J5. Leave those two pin 5 contacts unwired.
3. Follow the [build guide](../README.md#build-guide) for first power. Keep the mic lead unplugged. With the radio off, insert the TS plug. Set the volume and RV1 to minimum. Turn on the radio and raise them gradually while decoding known packets. Mark the working volume.

### Microphone and PTT lead

Count the contacts on the **original hand mic** first. This guide covers six contacts only. The manual mentions eight, and [a TH-9800 owner reports a wiring difference](https://forum.digirig.net/t/cable-for-tyt-9800/748). Treat the [reported RJ12 numbers](https://unleashedbbs.com/hamradio/packet-node) as a cross-check. **Never short unknown radio pins to find PTT.**

| DigiDIN J2 | Wire to verified mic contact | Reported RJ12 number |
|---|---|---|
| 1 · TX | Through the 1 µF capacitor in series to MIC | 5 |
| 2 · RG | Mic ground | 4 |
| 3 · PTT | Active-low PTT | 6 |
| 4, 5, 6 | Leave open | — |

1. Unplug the original mic. Measure resistance across its contacts while pressing and releasing PTT. Look for a pair that drops to low resistance only while pressed. Hold the two modular plugs side by side with contacts facing the same way. Map each matching pigtail wire by continuity.
2. Disconnect the radio from its power supply. Keep the stripped wires separate and plug the pigtail into the mic jack. Check which member of the pair connects to the radio’s negative power lead. That is mic ground. Unplug the pigtail. On the reported layout MIC lies between PTT and ground. Verify MIC from the matching mic schematic or trace the mic audio lead. **If any contact is uncertain, stop at receive-only.**
3. Insulate unused wires individually, including any supply lead. With the radio and USB disconnected, plug the Mini-DIN insert into J2. Match each solder terminal by continuity to the J5 pads marked **1 TX**, **2 RG** and **3 PTT**. Unplug before soldering.
4. Put the capacitor in the TX wire to block any mic bias from reaching R9 (100 Ω to RG in MIC mode). Check each side separately. The capacitor should block steady DC. Verify RG and PTT end to end and check that PTT is open to RG.
5. Unplug both radio leads. Run the [off-radio PTT test](../README.md#build-guide) and remove the test battery and JP4. Verify the PTT voltage and sink current for your radio before connecting it. With power off, set **JP1 open, JP2 closed, JP3 on 2–3 (MIC)** and RV2 at minimum. Reconnect both leads with a rated 50 Ω dummy load on the radio. Use low power and a short timeout. Fit JP4 last. Confirm key and release, then adjust RV2 while measuring deviation.

## Baofeng UV-5R

**Prototype · bench testing pending.** One cable connects DigiDIN J2 to the UV-5R’s Kenwood K1 speaker/mic jack for 1200-baud APRS with hardware PTT. Leave J3 unused. The capacitor and both resistors go in the cable.

> **Keep the two plug sleeves separate.** The 3.5 mm sleeve is PTT. Connecting it to the 2.5 mm sleeve can hold the radio in transmit even with JP4 removed. Turn the radio off before inserting or removing the plug.

### UV-5R parts

**Amazon US paid links.** As an Amazon Associate I earn from qualifying purchases.

- One [6-pin Mini-DIN male plug](https://www.amazon.com/dp/B0DXV4X3YP?tag=ki5qhc00-20) (select **6 Pin**) and one [UV-5R K1 speaker/mic pigtail](https://www.amazon.com/s?k=Baofeng+UV-5R+Kenwood+K1+2+pin+speaker+mic+repair+cable+bare+wire&tag=ki5qhc00-20). Choose a passive lead with separate wires for all four signals below. Avoid USB programming cables and listen-only leads.
- One [1 µF nonpolar film capacitor](https://www.amazon.com/s?k=1uF+50V+polyester+film+capacitor+through+hole&tag=ki5qhc00-20) rated at least 25 V, one [4.7 kΩ resistor](https://www.amazon.com/s?k=4.7k+ohm+1%25+quarter+watt+metal+film+resistor&tag=ki5qhc00-20) and one [470 Ω resistor](https://www.amazon.com/s?k=470+ohm+1%25+quarter+watt+metal+film+resistor&tag=ki5qhc00-20). Use ¼ W, 1% resistors.
- [Heat-shrink tubing](https://www.amazon.com/s?k=small+diameter+heat+shrink+tubing+assortment&tag=ki5qhc00-20) and a [multimeter](https://www.amazon.com/s?k=digital+multimeter+continuity+buzzer&tag=ki5qhc00-20) for continuity and resistance checks.

### Wire the K1 cable

Disconnect USB and the radio. Remove the jumpers. Identify each pigtail wire by continuity against the [K1 pinout](https://esp32idf-aprs.readthedocs.io/en/latest/en/hardware.html#baofeng-uv-5r-and-k-plug-hts). The tip is the end, the ring is the middle contact and the sleeve is nearest the cable. Ignore wire colors. Insert the loose Mini-DIN into J2 and match its solder terminals to the labeled J5 pads with the meter. Unplug before soldering.

```text
UV-5R K1                                     DigiDIN J2
3.5 mm ring    MIC   ───[1 µF film]───────── 1 TX
3.5 mm sleeve  PTT   ─────────────────────── 3 PTT
2.5 mm tip     SPK   ───[4.7 kΩ]──┬───────── 5 RX
                                  │
                               [470 Ω]
                                  │
2.5 mm sleeve  GND   ─────────────┴───────── 2 RG
```

The capacitor blocks mic bias. The 470 Ω resistor goes **between J2 pins 5 and 2**, after the 4.7 kΩ resistor. This reduces speaker voltage about 11:1 before the board loads the divider. Leave the 3.5 mm tip, 2.5 mm ring, J2 pins 4 and 6 and the Mini-DIN shell unconnected. Insulate spare wires separately and strain-relieve the splice.

### Check and test the UV-5R

1. **Cable alone, both ends unplugged.** Check continuity from each sleeve to its own J2 pin. The sleeves must read open to each other, even when flexed. Expect about 4.7 kΩ from the speaker tip to pin 5, 470 Ω from pin 5 to pin 2 and 5.17 kΩ from the speaker tip to its sleeve. The mic path to pin 1 should block steady DC. Check for unintended shorts before connecting either end.
2. **Check PTT off the radio.** Unplug both TH-9800 leads if fitted. Close JP1 and JP2. Leave JP3 and JP4 open. Run the [first power and off-radio PTT checks](../README.md#build-guide), then remove the test battery and JP4. With USB disconnected and only J2 plugged in, confirm the sleeves still read open to each other.
3. **Receive first.** Disable VOX and battery save on the UV-5R. Switch it off, fully seat the K1 plug and leave JP3 and JP4 open. Start with RV1 and radio volume low. Raise them gradually until Dire Wolf decodes known packets. Mark the volume setting.
4. **Transmit test.** Verify the radio’s PTT voltage and current against U3’s switching capability. Use low power, a short transmit timeout and a rated 50 Ω dummy load. Power down, set JP3 to **2–3 (MIC)**, turn RV2 to minimum and fit JP4 last. Enable CM108 PTT in Dire Wolf. Check for no transmission at startup and prompt release after each key. Raise RV2 gradually while checking deviation and decoding on a second receiver. If the radio stays keyed, switch it off immediately and recheck the sleeves.

## Other radios

J5 exposes the same four signals as J2. Use one connection at a time. Verify each radio’s pinout and levels before adapting a cable. For floating speaker outputs, keep JP1 open and use both J3 pads with attenuation suitable for that radio.
