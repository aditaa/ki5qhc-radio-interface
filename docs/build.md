# Building A3

[Compare board shops and find parts](sourcing.md)

## Factory order

Extract the release archive. Upload order/A3-Gerbers.zip without unpacking the inner ZIP. Quote two layers, 90 x 73 mm, FR4, 1.6 mm, 1 oz, green soldermask, white top legend, lead-free HASL subject to manufacturer review. For assembly add order/A3-BOM.csv and order/A3-CPL.csv. Select top-side SMT only, Economic where available. Through-hole parts including USB-B are excluded.

Check 21 distinct part rows and 38 placements. Viewed from the top, USB-B faces the upper edge, U1 pin 1 is upper left, D3 and D4 cathodes are left. The CPL uses the upper left origin, right positive X and down negative Y. If the preview is offset or rotated, stop and review. Compare the actual quote against the [board view](Top.png).

## Hand assembly

1. Inspect the unpowered board for shorts, especially U1. Dry fit J1, transformers, pots, panel jack and housing. Four 3.2 mm holes have centers at (4,4), (86,4), (4,69), (86,69) mm from the upper left. Use insulating hardware. The USB-B face projects approximately 1.5 mm past the board edge. Verify access with a real plug before drilling the enclosure.
2. Install the through-hole USB-B socket J1 on the top side with its opening outward. Solder all four signal pins and both shield tabs. Pin 1 is VBUS, 2 D-, 3 D+, 4 USB common, both shell tabs USB common. No external power supply goes into the interface.
3. Install U3 with notch toward the upper edge and pin 1 in the square pad. Fit headers and jumpers per the settings below. Leave J4 open. Shorting its first two pins keys PTT even with JP4 removed.
4. Fit the two linear trimmers and set the center wiper near zero ohms to terminal 1 (right pad). Fit [TY-400P](https://www.triadmagnetics.com/Asset/TY-400P.pdf) transformers with pin 1 dot toward the square pad. Meter each vertical winding pair separately before fitting. Spacing is 10.668 mm across and 9.525 mm vertically. Avoid any connection between USB common G and radio common RG.
5. Mount the female Mini-DIN socket in an insulating panel. Run short internal leads between the numbered socket contacts and the same-numbered J2 pads. J2 pad 1 is square, followed by 2 through 6 from top to bottom. Leave pins 4 and 6 unconnected. Keep the socket shell isolated from USB ground. Check plug-to-pad continuity before applying power.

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
- TH-9800 option requires a different harness. Remove JP1. Connect both floating speaker wires separately via J3 pins 1 and 2 with appropriate external attenuation, leaving J2 pin 5 unused. Never ground either speaker output. The normal six-pin socket alone does not carry this separate return. Verify exact radio mic/PTT pinout and levels before connecting. This harness has not been validated.

## Commission one unit

With power off check J1 pin 1 to pin 4 for shorts and G to radio ground for isolation. Start with no radio, no JP4 and a current-limited USB supply. Check D4, 5 V supply, 3.3 V at C2, 1.8 V at C1 and approximately half supply at U2 output. Use a USB Type-B data cable to the host. Confirm playback and capture in aplay -l and arecord -l and the HID device in the Dire Wolf cm108 utility. Set the ALSA card in tk790.conf. Disable mic boost, automatic gain and loopback. Keep transmit disabled and verify receive decoding first.

For off-radio keying test fit JP4. Use an isolated 3 V battery through 10 k to J2 pin 3, negative to J2 pin 2. Check near 3 V idle and near zero keyed with D3 lit. Check startup and USB disconnection. Remove battery, test resistor and JP4. Confirm no unwanted keying before connecting the radio.

Check TX level into 10 k on J2 pins 1–2 using a scope. Verify the radio locks on 144.390 MHz, below the K split factory range. Use a rated 50 ohm load and service monitor before antenna operation. Set licensed call, minimum radio power, short time-out and wide FM with tones off. Enable PTT CM108 in the config only after matching audio and HID, then install JP4 with power off. Check carrier frequency, both tones, deviation, release and independent packet decoding. Increase RV2 from zero. Use JP2 open only when needed. No RF performance, EMC, gain, or USB enumeration has yet been tested on hardware.

