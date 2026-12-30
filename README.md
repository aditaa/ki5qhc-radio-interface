# KI5QHC Radio Interface · A5 Gain

An open-source USB audio and push-to-talk interface for **1200-baud AFSK packet radio**. One USB cable carries audio and PTT between the host and a CM108B. Two transformers isolate the audio paths, and an optocoupler isolates PTT. The board includes adjustable RX and TX levels and switchable transmit gain. Run a software TNC such as [Dire Wolf](https://github.com/wb2osz/direwolf) on the host.

**Prototype status** · The design passed KiCad and assembly-file checks. Hardware fit, audio performance, USB operation, PTT release and RF behavior still need bench testing. [Test plan](docs/test.md)

[Build guide](docs/build.md) · [Circuit PDF](docs/Circuit.pdf) · [Parts and sourcing](docs/sourcing.md) · [Kit costs](docs/kits.md) · [Verify the design](docs/rebuild.md)

![A5 Gain component side with USB-B at upper left and six-pin Mini-DIN at upper right](docs/Top.png)

## Build your own

1. Download the repository at one commit. Use the [Gerbers](order/A5-Gain-Gerbers.zip), [SMT bill of materials](order/A5-Gain-BOM.csv) and [placement file](order/A5-Gain-CPL.csv) together. Use the 24-line BOM with C19702 at C3. The board is 90 × 73 mm with 43 top-side SMT placements.
2. Buy the [through-hole parts](docs/hand.csv). The [LCSC import file](order/A5-LCSC-5.csv) covers five boards including minimum pack quantities. Both sockets mount directly on the PCB.
3. Follow the [assembly guide](docs/build.md). **Fit U2 and leave R19 empty**, even though the board legend shows both options. Keep JP4 open until PTT has been checked off-radio.
4. Verify the [radio cable](docs/build.md#radio-cable) against the specific radio. Start with the [receive-first Dire Wolf example](docs/tk790.conf). The TK-790 K split starts at 148 MHz, so 144.390 MHz needs separate radio verification.

## Open hardware and costs

You can build, modify, share and sell this design under the [share-alike licenses](LICENSE.md). All editable [KiCad sources](hardware/), [manufacturing files](order/) and [build tools](tools/) are available here. No purchase from KI5QHC is required.

The revised estimate with 10 µF at C3 and loose parts is **$63.99 for five kits**, or about **$12.80 each** before additional charges and labor. See [cost assumptions and planned kits](docs/kits.md). Both planned kits exclude external cables. The [sourcing guide](docs/sourcing.md) labels optional Amazon affiliate links and the JLCPCB referral.

Hardware uses CERN-OHL-S-2.0, software uses GPL-3.0-or-later and original documentation uses CC BY-SA 4.0. If you distribute a modified build, provide its matching source and retain the required notices.
