# A5 Gain radio cables

[Back to the build guide](../README.md#build-guide) · [Board photo](../docs/Top.png)

## Kenwood TK-790

Build a four-wire cable from **A5 Gain J2** to the **rear DB25 accessory socket** for 1200-baud packet. Both cable ends are male. This wiring has been checked against the design and service manual. Bench testing is pending.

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

## Other radios

J5 exposes the same four signals as J2. Use one connection at a time. Verify each radio’s pinout and levels before adapting the cable.

**Floating speaker outputs, including the proposed TH-9800 harness.** Open JP1. Use both J3 pins for the two speaker wires with appropriate external attenuation. Leave J2 and J5 pin 5 unused. Never ground either speaker wire. Verify the radio’s mic and PTT wiring separately. This harness is untested.
