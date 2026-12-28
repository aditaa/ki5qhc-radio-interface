# KI5QHC Radio Interface

**Open hardware · Revision A3 · Unbuilt engineering prototype**

Build your own isolated USB audio and push-to-talk interface for 1200-baud AFSK packet radio. The design uses a CM108B USB audio chip, two audio transformers and a PC817A optocoupler. A standard USB Type-B socket replaces the permanent USB lead. The radio connects through a six-pin Mini-DIN jack wired to the board.

**You can order this design from any manufacturer, modify it, share it and sell your own builds under the [share-alike licenses](LICENSE.md).** No purchase from KI5QHC, proprietary firmware or paid download is required. The same board sources, order files, hand parts list and test plan are available to everyone. Commercial chips and manufacturer services remain third-party products.

[Parts, cables and supplier disclosure](docs/sourcing.md)

[Download releases](https://github.com/aditaa/ki5qhc-radio-interface/releases) · [Order your own](docs/build.md) · [Circuit PDF](docs/Circuit.pdf) · [All hand parts](docs/hand.csv) · [Test status](docs/test.md)

![A3 board, component side, showing solder pads and legend](docs/Top.png)

## Three ways to build

| Option | What you get | What you do |
|---|---|---|
| Self-source | Free editable files and fabrication data | Choose a vendor, buy the parts, assemble and test |
| DIY kit from KI5QHC · planned | PCB with factory SMT installed, loose hand parts, USB-B and Mini-DIN sockets, internal hookup wire and jumpers | Solder through-hole parts, mount the jack, assemble and test |
| Assembled unit from KI5QHC · planned | The same circuit assembled, housed and individually bench-tested before shipment | Supply both cables and configure your station |

**Neither product includes a USB cable or a radio cable.** Use a USB data cable with a standard Type-B device end and a radio-specific Mini-DIN cable. See the [connector and jumper guide](docs/build.md#radio-cable). The radio, computer, antenna and power supply are separate. No prices, orders or delivery dates are being offered here. The DIY enclosure and mounting hardware are builder-supplied. See [kit scope and costs](docs/kits.md).

## Before you spend money

A3 has passed digital consistency checks. **No board has been assembled or tested.** Physical fit, USB enumeration, audio levels, PTT release, RF behavior and EMC remain unverified. Start with a single finished prototype. Read the [acceptance checklist](docs/test.md) and report results with revision and part numbers in [Issues](https://github.com/aditaa/ki5qhc-radio-interface/issues). Never post credentials or private radio programming.

The first wiring example is the Kenwood TK-790. The K variant's published frequency range begins at 148 MHz. This interface cannot guarantee operation at 144.390 MHz. The board does not program radios, supply RF power or implement a TNC in firmware. The host runs software such as [Dire Wolf](https://github.com/wb2osz/direwolf).

## Source map

- [hardware](hardware/) contains KiCad 7 PCB, embedded-symbol pin schematic and electrical tables.
- [order](order/) contains a matching Gerber ZIP, top-side assembly BOM and placement CSV. Use all three from the same revision.
- [docs](docs/) contains the circuit, build instructions, test record and receive-first configuration.
- [tools](tools/) contains the board generator, router and validation scripts. [Rebuild and verify](docs/rebuild.md).
- [LICENSE.md](LICENSE.md) describes hardware, software and documentation rights. Include the source location with distributed boards.

A3 supersedes the earlier captive-lead prototype. Its outline is **90 × 73 mm**. Earlier board files and placement coordinates are incompatible.
