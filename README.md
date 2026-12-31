# KI5QHC Radio Interface · A5 Gain

A USB interface for **1200-baud APRS and packet radio**. One USB cable carries audio and push-to-talk between a computer or Raspberry Pi and the board. A5 Gain isolates the radio’s audio and PTT lines and has separate receive and transmit level controls.

**Prototype · Bench testing is pending.** Designed for 1200-baud AFSK with [Dire Wolf](https://github.com/wb2osz/direwolf). No 9600-baud support is claimed.

[Build and test](docs/build.md) · [Parts and cables](docs/sourcing.md) · [Schematic](docs/Circuit.pdf) · [KiCad source](hardware/) · [Rebuild](tools/)

![A5 Gain component side, USB-B on the left and six-pin Mini-DIN on the right](docs/Top.png)

## Order a board

| Step | Files |
|---|---|
| Fabricate the PCB | [Gerbers ZIP](order/A5-Gain-Gerbers.zip) · 90 × 73 mm, two layers |
| Assemble the top side | [BOM](order/A5-Gain-BOM.csv) and [placement file](order/A5-Gain-CPL.csv) · 24 part types, 43 placements |
| Finish by hand | [Parts per board](docs/sourcing.md) or [LCSC import for five boards](order/A5-LCSC-5.csv) |

Use files from the same revision. **Fit U2 and leave R19 empty.** Check the [placement preview](docs/build.md#order-and-inspect) before approving assembly.

You can build, modify and sell this design under the [share-alike licenses](LICENSE.md). All files are free. The parts guide includes optional affiliate links.
