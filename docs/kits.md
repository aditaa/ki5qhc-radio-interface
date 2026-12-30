# A5 Gain kit contents and costs

The design files are free. DIY and assembled kits are planned. Neither is offered for sale here. All three build paths use the same [open design](../LICENSE.md).

| Option | Included | Builder supplies |
|---|---|---|
| Self-source | [Design and manufacturing files](../order/) | Board fabrication, parts, assembly and testing |
| DIY kit | Board with all 43 SMT placements, USB-B and six-pin Mini-DIN sockets, two trimmers, header pins and shunts | Through-hole soldering, insulating case, mounting hardware and testing |
| Assembled unit | Same electronics, hand parts installed, insulating housing, mounting hardware and an individual [test record](test.md) | Station configuration |

Both planned kits exclude USB and radio cables. Choose a USB data cable with a Type-B device end and a radio-specific cable. See the [parts and cable guide](sourcing.md).

## Five-board estimate with revised C3

| Item | USD |
|---|---:|
| Original bare PCB quote | $2.00 |
| Original Economic assembly quote, including components and fees | $55.93 |
| Estimated change in capacitor cost for the batch | $0.22 |
| Estimated loose parts including minimum purchases | $5.84 |
| **Total** | **$63.99** |
| **Per board, assuming five usable units** | **$12.80** |

The original [quote details](quote-5.csv) include $37.79 for 23 component lines and $6.18 in extended part charges. Those amounts are already in the $55.93 assembly subtotal. The current BOM has 24 lines. The estimated difference is 20 purchased C19702 at $0.0131 each less five C15849 at $0.0087 each, assuming the same minimums and attrition model. Refresh the factory quote before ordering. The [catalog calculation](cost-Gain.csv) uses estimated component prices for comparison. Add any extra freight, duty, tax, labor, cases, rejected boards, test time and packaging before pricing a finished kit.

Download [the calculator](cost.html) and open it locally to enter your own order totals. The [quantity estimates](estimates.csv) use the factory quote for five boards only. For larger runs the model assumes $0.80 per bare board, $8.18 setup, $1.53 stencil, two $3.07 feeder charges and $0.0016 per SMT joint. See the [SMT price snapshot](../hardware/catalog.csv) and [hand BOM](hand.csv). Inventory and prices change. Confirm the current quote before purchasing.
