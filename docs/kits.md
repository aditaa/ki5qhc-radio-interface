# Kit contents and cost transparency

A3 is an engineering prototype. No kits have shipped. The DIY and assembled versions use the same design and carry the same open licenses. No paid version unlocks different features.

[Source your own parts and cables](sourcing.md)

## What a kit pays for

- **Build independently** with the [fabrication files](../order/) and [hand BOM](hand.csv). The files are free. Pay your chosen suppliers for manufacture, parts and shipping.
- **DIY kit, planned.** One board with the 38 top-side placements already installed. Include the loose electronic parts, both sockets, internal hookup leads, headers and shunts from the hand BOM. Builder provides soldering supplies, housing, mounting hardware, tools and testing.
- **Assembled unit, planned.** The same board with the hand components installed, internal wiring and panel jack fitted, insulating housing and mounting hardware. Complete and record the acceptance tests before offering a unit for sale.

No external cables come with either option. A price would pay for fabrication, parts, sourcing, assembly where applicable, testing, packaging and support. There is no mandatory design fee. This project does not yet have a production quote or a retail price.

## Compare quotes

For each run record the board revision, quantity, currency and quote date. Include setup, feeder charges, stencil, board fabrication, top-side parts and placement once. Do not add the same components again if the quote includes them. Add incoming freight, duties and hand parts including any minimum-order excess. Divide by the expected number of usable units. Add per-unit housing, labor, test time and packaging where applicable.

The TH sockets replace the old captive leads. Do not use A2 prices as a quote for A3. The [Mini-DIN jack](https://www.jameco.com/z/MD-60CV-Jameco-ValuePro-Connector-Circular-Mini-DIN-Female-6-Position-Solder-Bucket-Straight-Panel-Mount_2076762.html) mounts on a panel and needs internal wires. The [USB socket](https://www.arrow.com/en/products/usb-b1hsb6/on-shore-technology.html) mounts on the PCB. Check the matching connector drawings before committing to a case.

## Sourcing and substitutions

The factory BOM uses specific JLCPCB library IDs. Equivalent passives in the design source can have different manufacturer numbers. Match the value, package, voltage rating, dielectric, tolerance and pinout. Keep the exact CM108B and MCP6001T-I/OT pinout. Do not accept automatic substitutions based only on a similar name. Record all actual substitutions in the test log.

The reference transformers establish the board spacing. Generic 600:600 EI14 transformers may cost less, but are experimental substitutes. Verify fit, DC isolation, loss, distortion and level at both AFSK tones. Do not ship a silent substitution. Publish any validated alternatives by supplier, part number and board revision. Confirm applicable product, emissions and labeling requirements before sale.
