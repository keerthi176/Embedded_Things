# Presenter Guide: Embedded Systems Engineering

**Audience:** College students with introductory programming and electronics knowledge  
**Duration:** 90 minutes, plus optional 10-minute Q&A  
**Presentation:** [Open the interactive seminar](rtos_embedded_linux_seminar.html)

## Purpose and learning outcomes

Help students understand embedded engineering as one connected discipline: physical signals enter a system, hardware and software process them, communication moves information, and outputs affect the real world. Emphasize engineering choices over memorizing acronyms.

Students should leave able to describe an embedded system and its design cycle; explain the roles of an MCU, memory, peripherals, and interrupts; compare communication choices and RTOS/Linux; trace sensor-to-actuator behavior; identify basic safety and security considerations; and propose a practical project.

## 90-minute run of show

| Time | Section | Presenter focus |
|---|---|---|
| 0–5 | Welcome | Ask students to name a product containing a computer; introduce input → compute → output. |
| 5–11 | 1. Fundamentals | Define embedded systems; MCU vs MPU; requirements through maintenance. |
| 11–21 | 2. Microcontroller architecture | Trace CPU, memory, buses, GPIO, timers, ADC, and interrupts. |
| 21–29 | 3. Embedded C | Explain pointers, bit masks, volatile, and reset-to-main boot flow. |
| 29–36 | 4. Communication | Compare UART, SPI, I²C, CAN/CAN FD, USB, Ethernet, and wireless. |
| 36–42 | 5. Hardware interfacing | Trace sensor → conditioning → ADC → firmware → motor driver. |
| 42–50 | 6. RTOS | Tasks, priorities, preemption, queues, semaphores, mutexes, event groups. |
| 50–57 | 7. Embedded Linux | Boot flow, kernel, drivers, Device Tree, Yocto, Buildroot. |
| 57–62 | 8. IoT | ESP32 telemetry through MQTT/HTTP to gateway, cloud, or dashboard. |
| 62–66 | 9. Automotive | ECUs, CAN, BMS, EVs, ADAS, diagnostics. |
| 66–71 | 10. Safety and security | Watchdog limits, fault handling, secure boot, update recovery. |
| 71–74 | 11. Emerging technologies | TinyML, FPGA, RISC-V, robotics, digital twins. |
| 74–82 | 12. Demonstrations | Run one or two brief demos; ask students to predict outcomes. |
| 82–85 | 13. Career guidance | Present the skill sequence and a portfolio project idea. |
| 85–90 | Quiz | Students answer individually or in pairs; discuss explanations. |

For a 60-minute session, prioritize fundamentals, MCU architecture, C, protocols, interfacing, RTOS/Linux trade-offs, one demo, and the quiz. Summarize applications briefly. Reserve another 10 minutes for optional Q&A.

## Before the seminar

- Open the HTML presentation in a modern browser and check readability from the back of the room.
- The deck works locally. Web fonts need internet; system fonts are the fallback.
- Use the presentation’s Print control to print or save a PDF handout.
- Optional equipment: development board, USB cable, LED and resistor, pushbutton, and I²C sensor.
- Test the board, wiring, power, serial terminal, drivers, toolchain, and demo code beforehand.
- Prepare backup screenshots or a short recording in case hardware fails.
- Avoid mains-voltage demonstrations. Hazardous setups need properly rated isolated equipment and qualified supervision.

## How to explain the core ideas

Start with one product—a fan, smart meter, appliance, or vehicle controller. Ask what it senses, what decision it makes, and what it controls. Add terminology only when it helps explain the product.

- **MCU:** The CPU executes instructions; memory stores code and runtime data; peripherals connect the CPU to signals.
- **Interrupt:** A hardware event requests attention. Keep the handler short and defer longer work when appropriate.
- **RTOS:** A scheduler organizes concurrent work and timing. It does not prove deadlines will be met by itself.
- **Linux:** A larger software platform supports networking and applications, with added memory, boot, update, and maintenance needs.
- **IoT:** Decide what useful local behavior remains when the network disappears.
- **Watchdog:** It can trigger recovery from some hangs, but the system still needs a defined recovery behavior.

Explain platform choice through requirements. An MCU with an RTOS can suit bounded control and low power. Embedded Linux can suit storage, networking, rich interfaces, and complex applications. Some products use both, divided by timing, safety, reliability, and complexity.

## Demonstration scripts

### Button, GPIO, and interrupt (3–4 minutes)

1. Identify input pin, LED output, ground, and resistor.
2. Ask students to predict the LED behavior when the button is pressed.
3. Run polling, then an interrupt-driven version if available.
4. Show switch bounce or explain why debouncing is needed.
5. Ask why the interrupt handler should be short and what work can be deferred.

### Timer and PWM (3–4 minutes)

1. Show a PWM-controlled LED or low-voltage motor-driver setup.
2. Vary duty cycle and ask students to predict brightness or speed.
3. If possible, show the waveform on an oscilloscope or logic analyzer.
4. Explain that the driver and load determine physical behavior.

### Sensor and communication (4–5 minutes)

1. Read a sensor over I²C or SPI and print a labeled value over UART.
2. Decode address, clock, or data with a logic analyzer if available.
3. Demonstrate an invalid or disconnected sensor only if safe.
4. Ask what firmware should do with missing or out-of-range data.

Prefer one reliable, well-explained demo over several rushed demos.

## Questions for students

- What could happen if a temperature sample arrives late? Does the acceptable delay depend on the product?
- Which interface fits a debug console, several low-speed sensors, or a robust multi-node vehicle bus?
- Why can’t an MCU pin usually drive a motor directly?
- Which task should have higher priority: motor protection or display refresh?
- What should a connected device do when its network is unavailable?
- Which parts of a connected device need authentication or update protection?
- When might a Linux processor and microcontroller work better together?

## Quiz answer key

1. **A** — Missing a real-time deadline can make an otherwise correct result wrong for the system.
2. **B** — Volatile tells the compiler a value may change outside ordinary program flow; it does not provide synchronization or atomicity.
3. **C** — I²C commonly uses SDA and SCL.
4. **A** — A queue transfers data between tasks or supports deferred processing.
5. **B** — Typical startup: Boot ROM → bootloader → kernel → root filesystem and services.
6. **B** — Device Tree commonly gives hardware configuration to the Linux kernel.
7. **A** — Motor current generally exceeds safe GPIO capability; use a suitable driver and protection circuit.
8. **B** — Secure boot verifies software before execution and can reject unauthorized or modified images.

Let students answer first, then invite someone to explain the reasoning. Treat the quiz as a learning check rather than a high-stakes assessment.

## Closing

Suggest a next step: build a sensor monitor, document requirements, measure behavior, and explain what happens when a reading is invalid. Encourage students to show code, wiring, logs, measurements, and test results—not only a finished gadget.

## Reference materials

- Embedded_Systems_Engineering_Seminar.pptx
- microcontroller_architecture_interactive_presentation.html
- embedded_communication_protocols_and_hardware_interfacing.html
- digital_foundations_number_systems_logic_gates.html
- embedded_systems_interactive_seminar.html
