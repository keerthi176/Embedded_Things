# Communication Protocols — Student Reference

A protocol is a contract between communicating endpoints. It specifies more than the name of a bus: electrical signaling, timing, framing, roles, addressing or arbitration, error handling, and application meaning. A correct byte on the wrong voltage level or at the wrong time is still a failed interface.

## Quick comparison

| Protocol | Clocking | Typical signals | Topology / selection | Strong fit | Common failure |
|---|---|---|---|---|---|
| UART | Asynchronous | TX, RX, ground | Usually point-to-point | Console, modem, simple peripheral | Baud/frame mismatch, wrong voltage level |
| I²C | Synchronous | SCL, SDA | Shared, addressed bus | Short board-level sensor/peripheral links | Pull-up/capacitance issue, NACK, stuck bus |
| SPI | Synchronous | SCLK, MOSI, MISO, CS | Controller selects target | Fast short links, displays, flash, converters | Wrong mode/clock/CS or bit order |
| CAN | Synchronous bit timing, differential physical bus | CAN_H, CAN_L | Multi-node, message identifier arbitration | Robust automotive/industrial control | Termination, bit-rate, wiring, bus-off |

The table describes common use, not a guarantee. Confirm the target datasheet, transceiver, voltage, bus speed, topology, and supported software driver.

## UART

UART is a peripheral-level asynchronous frame. TX and RX are separate signal paths; endpoints share a reference ground. There is no clock wire, so both endpoints configure compatible baud rate, data bits, parity, and stop bits. A common teaching example is **8N1**: one low start bit, eight data bits, no parity, one high stop bit. Data is commonly sent least-significant bit first, but check the device contract.

The receiver detects the start edge and samples near expected bit centers. For 8N1, each payload byte takes ten bit-times, so payload throughput is less than the baud rate. A baud mismatch accumulates timing error across a frame.

UART does not define electrical voltage or cable topology. Logic-level UART, RS-232, and RS-485 are not interchangeable electrical interfaces. Use the appropriate transceiver and level limits.

**Debug sequence:** check ground and voltage first; inspect idle polarity, baud/bit period, start/data/parity/stop, bit order, then application framing/checksum.

## I²C

I²C uses a shared clock (SCL) and bidirectional data line (SDA). Devices commonly use open-drain outputs and pull-up resistors. A controller initiates a transfer with START, sends a 7-bit address plus a read/write direction bit, and the addressed target responds with ACK or NACK on the ninth clock. Data bytes are similarly acknowledged. STOP ends the transaction. SDA normally changes while SCL is low; START and STOP are the important transitions while SCL is high.

ACK means a receiver asserted the acknowledge bit. It does not prove that a higher-level operation succeeded. NACK can signal no device at that address, a rejected operation, or an intentional end of a read, depending on context.

Bus capacitance and pull-up strength affect rise time. Check address collisions, voltage domains, pull-ups, supported clock stretching, bus capacitance, and stuck-line recovery. Datasheets sometimes print the 7-bit address and sometimes show an address byte that includes the R/W bit; do not shift it twice.

**Debug sequence:** verify common ground and pull-ups; inspect SCL/SDA idle-high; decode START/address/RW/ninth ACK; check edge rise time; confirm timeouts and stuck-bus recovery.

## SPI

SPI is a synchronous shift interface. Common signals are SCLK, controller-to-target data (MOSI), target-to-controller data (MISO), and chip select (CS). The controller selects a target, supplies the clock, and shifts data in both directions at once. A transfer can receive meaningful data while transmitting a command or dummy byte.

CPOL sets the clock idle level; CPHA selects which edge captures data. Modes 0–3 are combinations of these choices. Both sides must agree on mode, bit order, maximum clock, setup/hold time, and CS behavior. SPI has no universal address, acknowledge, or frame format; those are device-specific. Multiple targets often require multiple CS wires.

**Debug sequence:** verify CS assertion and polarity; identify mode from the device datasheet; inspect clock idle and sampling edge; check bit order, byte order, maximum frequency, and MISO ownership.

## CAN

CAN is a multi-node message bus. The physical layer uses a differential pair through suitable transceivers. High-speed CAN topologies normally use a trunk with termination at the two physical ends; exact topology, cable, termination, bit rate, and common-mode range follow the system specification.

CAN identifiers label message meaning and priority; they are not node addresses. During arbitration, nodes transmit identifier bits while monitoring the bus. Dominant 0 overrides recessive 1. A node that sends recessive but observes dominant stops contending and retries later; the winning frame continues without being corrupted. For identifiers with the same format, a lower numerical ID wins because it presents dominant bits earlier.

A frame contains start, arbitration/identifier, control and data, CRC, ACK, and end fields. The ACK slot indicates at least one receiver recognized a valid frame at the protocol level; it does not prove the intended application processed the message. Error detection and retransmission help, but persistent errors can push a node bus-off and require system-level diagnosis.

**Debug sequence:** verify transceiver power and wiring; confirm CAN_H/CAN_L polarity and bus termination; check bit timing; inspect error counters and bus-off state; then review message IDs, load, and deadlines.

## Shared engineering workflow

1. Define producer, consumer, message meaning, update rate, deadline, and failure behavior.
2. Check electrical levels and physical topology before changing firmware.
3. Inspect a real trace with a scope or logic analyzer and compare it to the datasheet.
4. Add bounded timeouts, error counters, recovery behavior, and tests for missing/stuck/noisy links.
5. Keep transport framing separate from application semantics and safety decisions.

## Lab prompts

- Which protocol provides a shared clock? Which endpoint drives it?
- Where does a receiver acknowledge, and what does that ACK actually prove?
- Why does SPI need clock-mode agreement? What decides its frame length?
- Why can a CAN node lose arbitration and still avoid corrupting the winning message?
- What scope/logic-analyzer observation would distinguish a protocol bug from an application bug?
