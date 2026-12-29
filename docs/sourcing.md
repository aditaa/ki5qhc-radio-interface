# Where to source A5 Gain

**Referral disclosure** — KI5QHC may receive JLCPCB coupons when a new customer signs up through the referral link and places a first order. The Amazon links below are affiliate links. You can use any supplier and [download the design for free](../README.md).

**Prototype only.** A5 Gain has not been built or bench-tested. Check the [test record](test.md) before spending money. Start with a small run.

## Board and surface-mount assembly

Optional [JLCPCB referral link](https://jlcpcb.com/?from=XQKWOSGPEHUX) — KI5QHC may earn coupons for signup and first order.

Compare [JLCPCB without referral](https://jlcpcb.com/) and [PCBWay](https://www.pcbway.com/) with the same [fabrication files](../order/) and [build settings](build.md). Include setup, parts overages, shipping and taxes in both totals. Divide by the number of assembled boards you expect to use. The supplied BOM and placement file target JLCPCB. Confirm column mapping and part orientation with other shops.

## Parts you solder

The [hand BOM](hand.csv) includes stock and pricing snapshots. Use the [five-board order CSV](../order/A5-LCSC-5.csv) for LCSC. Pack minimums leave some extra headers and shunts.

**Amazon affiliate links** — As an Amazon Associate I earn from qualifying purchases. The searches below may show parts with different pin layouts. Before ordering, compare the seller’s drawing with the [PCB footprints](../hardware/A5.pretty/), especially the mounting tabs on both sockets.

| Part at LCSC | Per board | Amazon US search (paid links) | Fit check |
|---|---:|---|---|
| [Shou Han BF 90](https://www.lcsc.com/product-detail/C456014.html) | 1 | [USB-B socket](https://www.amazon.com/s?k=USB+2.0+type+B+female+right+angle+4+pin+PCB+through+hole+socket&tag=ki5qhc00-20) | Right-angle USB-B socket and two shield stakes |
| [Connfly DS1093-01-PN60](https://www.lcsc.com/product-detail/C77848.html) | 1 | [6-pin Mini-DIN socket](https://www.amazon.com/s?k=6+pin+mini+DIN+female+right+angle+PCB+mount+shielded+socket&tag=ki5qhc00-20) | Right-angle Mini-DIN, three shell tabs |
| [BOCHEN 3296W-1-103](https://www.lcsc.com/product-detail/C118954.html) | 2 | [10 kΩ trimmers](https://www.amazon.com/s?k=3296W-1-103+10K+multi+turn+trimmer+top+adjust&tag=ki5qhc00-20) | Top adjust, center wiper. Dry fit before soldering |
| [ZHOURI 40-pin strip](https://www.lcsc.com/product-detail/C2977586.html) | 9 pins | [Breakaway headers](https://www.amazon.com/s?k=2.54mm+40+pin+single+row+straight+male+breakaway+header&tag=ki5qhc00-20) | 2.54 mm pitch. Cut three pairs and one triple |
| [DEALON jumper caps](https://www.lcsc.com/product-detail/C2998928.html) | 4 | [Jumper caps](https://www.amazon.com/s?k=2.54mm+2+pin+jumper+caps+shunts&tag=ki5qhc00-20) | 2.54 mm pitch |

The factory installs both [HanRun HR228434 transformers](https://jlcpcb.com/partdetail/3135711-HR228434/C2895407), the [Lite-On optocoupler](https://jlcpcb.com/partdetail/liteon-LTV_817S_TA1C/C109227), amplifier, codec and other surface-mount parts. Check the [assembly catalog](../hardware/catalog.csv) before substituting anything. The [transformer drawing](https://datasheet.lcsc.com/datasheet/pdf/0a9d0a824d358f2595d808fc1691fbee.pdf?productCode=C2895407) gives pin orientation and pad dimensions. Verify audio levels under the actual radio load.

## Cables, tools and housing

**Paid links** — As an Amazon Associate I earn from qualifying purchases. Both Amazon cable searches below are affiliate links.

Both planned kits exclude external cables. Reuse a printer data cable if you have one. Match the host end to your computer or Pi and the device end to standard USB-B. Search for [USB-A to USB-B](https://www.amazon.com/s?k=USB+A+to+USB+B+printer+data+cable&tag=ki5qhc00-20) or [USB-C to USB-B](https://www.amazon.com/s?k=USB+C+to+USB+B+printer+data+cable&tag=ki5qhc00-20). Verify radio wiring against the [pinout](build.md) with a continuity meter. A matching plug alone does not establish compatibility.

**Amazon affiliate links** — For DIY assembly, gather a [temperature-controlled soldering iron](https://www.amazon.com/s?k=temperature+controlled+soldering+iron&tag=ki5qhc00-20), solder, flux, cutters and a [multimeter with continuity mode](https://www.amazon.com/s?k=digital+multimeter+continuity+buzzer&tag=ki5qhc00-20). Dry-fit the 90 x 73 mm board, both sockets and plugs before choosing an [insulating project box](https://www.amazon.com/s?k=ABS+electronics+project+box&tag=ki5qhc00-20). No specific enclosure has been verified.
