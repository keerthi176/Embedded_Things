# Embedded Systems Engineering
## Presenter Script and 3-Hour Delivery Plan

**Audience:** College engineering students  
**Seminar length:** 180 minutes including break, hands-on demonstrations, quiz, and Q&A  
**Presentation file:** rtos_embedded_linux_seminar.html

This is a speakable script, not a list of topics. Read the quoted paragraphs as written or adapt them to your voice. Text in square brackets is a presenter action, not something to say aloud. The slide deck has navigation buttons; use the left and right arrow keys to move. The 150-minute version is described at the end.

## Room setup and preparation

Before students enter, open the presentation, check the projector, and set the browser to fullscreen. Keep the presenter guide available on a tablet or printed copy. Put a development board, USB cable, LED and resistor, button, and sensor where students can see them. Test the exact demo setup beforehand. Keep a screenshot or short recording as backup. If hardware fails, continue with the saved evidence rather than spending seminar time repairing the setup.

Write this signal path on the board: **physical input → processor and software → communication → physical output**. Use a fan controller as the recurring example. This connects sensors, ADC, C, timers, RTOS, Linux, networking, safety, and testing.

## Timed agenda: 180 minutes

| Clock | Duration | Segment |
|---|---:|---|
| 00:00–00:04 | 4 min | Welcome and learning goals |
| 00:04–00:12 | 8 min | 1. Fundamentals |
| 00:12–00:25 | 13 min | 2. Microcontroller architecture |
| 00:25–00:34 | 9 min | 3. Embedded C |
| 00:34–00:46 | 12 min | 4. Communication protocols |
| 00:46–00:54 | 8 min | 5. Hardware interfacing |
| 00:54–01:01 | 7 min | Break |
| 01:01–01:14 | 13 min | 6. RTOS |
| 01:14–01:25 | 11 min | 7. Embedded Linux |
| 01:25–01:32 | 7 min | 8. IoT |
| 01:32–01:38 | 6 min | 9. Automotive systems |
| 01:38–01:46 | 8 min | 10. Safety and security |
| 01:46–01:52 | 6 min | 11. Emerging technologies |
| 01:52–02:12 | 20 min | 12. Practical demonstrations |
| 02:12–02:17 | 5 min | 13. Career guidance |
| 02:17–02:34 | 17 min | Technical deep dives (13 worked engineering prompts) |
| 02:34–02:39 | 5 min | Synthesis |
| 02:39–02:47 | 8 min | Interactive quiz |
| 02:47–03:00 | 13 min | Questions and close |

**Pacing note:** If you are behind, shorten the emerging-technology overview or take one demo instead of two. Keep the quiz and closing. Invite longer questions after the formal session.

## 00:00–00:04 — Welcome

[Show the title slide. Smile, look across the room, and pause before beginning.]

“Good morning, everyone. Today we are going to look inside the computers hidden in everyday products. We will follow a signal from a sensor, through hardware and software, and out to something physical such as a motor, a display, or a network.”

“This is a technical seminar, but you do not need to memorize a long list of acronyms. The skill I want you to practice is asking: What does this product need to do? How quickly must it respond? What can go wrong? And how would we prove that it works?”

[Ask for three examples. Take answers such as a washing machine, car, smart watch, router, or medical monitor.]

“Those are all useful examples. As we go, we will return to one simple product: a temperature-controlled fan. We will see how the same product connects sensors, a microcontroller, C, an RTOS, Linux, communication, and safety.”

[Point to the signal path written on the board.]

“Our path is: physical input, processor and software, communication where needed, and physical output. By the end, you should be able to explain every step.”

## 00:04–00:12 — Section 1: Fundamentals

[Show the fundamentals slides.]

“An embedded system is a computer built into a larger product to perform a particular function. The word embedded reminds us that the computer is part of a system around it. A washing machine is not just a processor. It also includes water valves, a drum motor, buttons, sensors, a power supply, and a person using it.”

“Compare that with a laptop. A laptop is designed to run many kinds of applications. A washing-machine controller is designed around a much narrower job, but it still has to handle real inputs, electrical limits, timing, faults, and maintenance.”

[Point to the architecture diagram.]

“The basic pattern is input, processing, and output. A temperature sensor gives us a measurement. The processor runs firmware that decides whether the fan should turn on. An output signal controls a driver, and the driver supplies the current the motor needs.”

“Notice the distinction between the processor pin and the motor. The pin carries a logic signal. It normally cannot safely supply the motor current. That is why hardware and software engineers have to understand each other’s part of the design.”

“Embedded products also have constraints: power, cost, size, temperature, startup time, response time, reliability, and product lifetime. A design that is technically clever but uses too much battery or cannot be serviced may still be a poor product.”

[Mini activity, two minutes.]

“Take two minutes with the person next to you. Write one testable requirement for a room-temperature monitor. Try to include a number or a condition. For example, ‘The display should update quickly’ is difficult to test. ‘The display updates at least once every two seconds’ is measurable.”

[Invite one or two answers.]

“Good requirements make design and testing easier. The design cycle is not just build once and finish. We define needs, select hardware, design firmware, build and debug, validate, deploy, and maintain.”

## 00:12–00:25 — Section 2: Microcontroller architecture

[Show the MCU-versus-MPU slide.]

“A microcontroller, or MCU, combines a CPU core, memory, and peripherals on one chip. It is a common choice for direct control, low power, and modest memory needs. A microprocessor or application processor usually has more external memory and can run a richer operating system such as Linux.”

“Neither one is automatically better. A small battery sensor may benefit from an MCU. A smart camera with a user interface, network services, and large image processing needs may justify an application processor. Some products use both: Linux for the interface and networking, and an MCU for predictable control.”

[Show the Cortex-M architecture slide.]

“Inside a microcontroller, the CPU executes instructions. Registers hold working values. The program counter tracks where execution is going. The stack supports function calls and local variables. Flash holds code when the power is off; SRAM holds the active data while the device runs.”

“The processor reaches memory and peripherals through buses and addresses. Many peripherals are memory mapped. That means firmware reads or writes a documented address to configure a timer or inspect a status bit. Those addresses are specific to the chip, so engineers use the vendor reference manual and device headers.”

[Show GPIO, timer, ADC, and PWM slide.]

“GPIO is a general-purpose digital pin. We can configure it as an input or output, but we also need to select electrical settings and check how the board is wired. A timer measures or generates time more reliably than a software delay loop. PWM controls the fraction of time a signal is high, which is useful for controlling average power to an LED or a motor driver.”

“An ADC turns an analog voltage into a number. The result depends on reference voltage, resolution, sampling time, noise, and the signal source. A number in software is only as trustworthy as the measurement path that produced it.”

[Show interrupts slide.]

“An interrupt lets hardware ask the CPU for service when an event happens. Without interrupts, a program can repeatedly poll a status flag. Polling is simple and can be perfectly suitable. Interrupts are useful when the event is asynchronous or when we want to avoid checking constantly.”

“An interrupt service routine should normally be short. Capture the event, clear its source, and defer longer work to the main loop or an RTOS task. If an interrupt performs long calculations or waits on a peripheral, it can delay other work.”

[Ask students what they remember from the block diagram.]

“Let’s check the path. If we sample a sensor voltage, which peripheral converts it into a number? If we need a regular sample interval, which hardware block can help us? Good: ADC and timer.”

## 00:25–00:34 — Section 3: Embedded C

[Show the C fundamentals slide.]

“C is common in embedded firmware because it gives us control over memory and hardware. That control also means we must be careful. A pointer is an address. If that address is wrong, or a buffer length is wrong, we can corrupt memory.”

“Fixed-width types such as uint8_t and uint32_t are useful when the width matters. But precise types do not automatically make code safe. We still need bounds checks, clear ownership of buffers, error handling, and compiler warnings.”

[Show the bit operations example.]

“Peripheral registers often contain several independent control bits. A mask lets us set, clear, or test selected bits. For example, setting bit five changes one selected field while leaving other bits alone.”

“Read the device documentation carefully. Some registers have special rules. For example, a status bit may be cleared by writing a one to it. A generic read-modify-write operation could be incorrect for that register.”

[Point to volatile card.]

“Volatile is often misunderstood. It tells the compiler that a value may change outside ordinary program flow, such as a hardware register. It does not make an operation atomic. It does not make a variable safe between a task and an interrupt. For shared state, we still need appropriate synchronization.”

[Show the boot-flow slide.]

“When the device resets, execution does not simply jump magically into our application. The processor follows a reset vector. Startup code initializes memory and the C runtime, and then calls main. Some products also have a bootloader that selects or updates the application.”

“If main never starts, the application logic may not be the problem. Check power, clock, reset, vector table, linker placement, watchdog behavior, and early startup. This is a good example of debugging the system in stages.”

## 00:34–00:46 — Section 4: Communication protocols

[Show the protocol selection slide.]

“Communication protocols are tools. We select one based on distance, number of devices, throughput, latency, noise, wiring, and power. There is no single best interface.”

“UART is common for a debug console or a simple module. The endpoints agree on baud rate and frame format. SPI uses clock and data wires and often a separate select signal for each device. It can be fast but uses more pins. I²C uses two shared wires, data and clock, and addresses devices on the bus. It needs pull-up resistors and careful attention to bus capacitance.”

[Pair activity, three minutes.]

“Turn to a partner. Choose an interface for a debug console, a fast display, and several low-speed sensors. You have two minutes. Be ready to say one reason and one trade-off for each choice.”

[Take two quick responses.]

“CAN is designed for robust multi-node communication. Nodes send messages with identifiers. If two nodes begin transmitting together, arbitration lets the higher-priority message continue. CAN FD supports larger payloads and can use a faster data phase when configured across the network.”

“USB and Ethernet bring broader ecosystems and higher-level software. Wireless options such as BLE, Wi-Fi, Zigbee, LoRaWAN, and cellular make different trade-offs in power, range, throughput, and coverage. The product requirements choose the link.”

[Show the protocol decision table or slide cards.]

“An interface problem can look like a software problem. Before changing code, check shared ground, logic voltage, pin assignment, pull-ups, termination, baud rate, clock mode, and the actual signal on the wire. A logic analyzer can show whether the expected bits are present.”

## 00:46–00:54 — Section 5: Hardware interfacing

[Show the signal chain.]

“A sensor does not directly give us ‘temperature’ inside the CPU. It produces an electrical signal. The signal may need protection, filtering, amplification, or level shifting. An ADC or digital bus turns it into data the firmware can use.”

“Measurement quality depends on resolution and noise, but also on grounding, reference voltage, sampling rate, source impedance, calibration, and sensor placement. If the value jumps around, it may not be a software bug.”

“On the output side, a motor or relay usually needs a driver. The driver is selected for voltage, current, heat, and switching behavior. Inductive loads can produce voltage spikes, so protection matters.”

“For a fan controller, we might sample temperature every half second, validate the value, compare it with a threshold, and adjust PWM. Hysteresis can prevent rapid on-off chatter when the temperature sits near the threshold.”

[Ask for failure mode.]

“What should happen if the sensor disconnects? Should the fan stop, run at a safe speed, or raise an alarm? That answer comes from the product’s safety and operating requirements, not from a generic coding rule.”

## 00:54–01:01 — Break

“Let’s take an eight-minute break. When we return, we will move from simple firmware into operating systems and larger product architectures. Please leave the board powered only if the demo setup is designed to remain on.”

[During break, prepare RTOS or Linux demo material.]

## 01:01–01:14 — Section 6: RTOS

[Show the real-time slide.]

“Real time does not simply mean fast. It means the system must produce the correct result within a required time. A correct fan-control decision that arrives too late may still be wrong for the product.”

“Some deadlines are strict. Others are softer: a delayed display refresh may annoy a user but not create a hazard. Engineers need to state the deadline and then reason about worst-case response, not only average performance.”

[Show the task and scheduler slide.]

“An RTOS lets us organize independent work into tasks. In the temperature monitor, one task reads the sensor periodically, another processes and checks values, another updates the display, and an alarm task can respond to a threshold.”

“Each task has state and a stack and may have a priority. A preemptive scheduler can interrupt lower-priority work when a higher-priority task becomes ready. That helps organize timing, but it does not make the system deterministic automatically.”

[Draw the data flow.]

“The sensor task can send a validated sample to a queue. The processing task receives it and checks thresholds. The display task can run at a lower urgency. Priorities should come from deadlines and blocking behavior, not from a guess that everything important must be high priority.”

[Explain synchronization.]

“A queue transfers data. A semaphore signals events. A mutex protects a shared resource. Event groups represent flags. These are tools, and each tool implies a design decision: how deep is the queue, what happens when it fills, who owns the data, and how long can a lock be held?”

“Concurrency introduces races, deadlocks, starvation, and priority inversion. A task can fail rarely because timing changes with workload. Measure execution time, stack use, queue depth, and response under realistic load.”

[Quick check.]

“If a display refresh and a motor protection task are both ready, which one should run first? The answer should follow the requirement: if motor protection has a tighter deadline, it receives the priority needed to meet it.”

## 01:14–01:25 — Section 7: Embedded Linux

[Show the Linux overview.]

“Embedded Linux is useful when a device needs a rich software platform: network services, filesystems, complex applications, storage, or a user interface. Compared with a small MCU, it needs more memory and storage and has more components to configure and maintain.”

“Linux has user space and a kernel. Applications and services run in user space. The kernel manages processes, memory, filesystems, networks, and device drivers. A driver connects operating-system interfaces to hardware.”

[Walk through boot diagram.]

“A typical boot chain begins in Boot ROM, continues through a bootloader, loads the Linux kernel and a board description, mounts a root filesystem, starts services, and then launches the product application. The exact sequence depends on the board.”

“Device Tree describes hardware configuration on many platforms. Yocto and Buildroot help produce a target-specific image. Cross-compiling means building on a development computer for the processor and software environment of the target board.”

“Standard Linux scheduling is general purpose. It can be configured for better latency, including with PREEMPT_RT, but a hard real-time claim needs system-level analysis and measurement. Choosing Linux does not remove timing requirements.”

[Check for understanding.]

“If a board prints bootloader messages but never starts the application, what stage might have failed? It could be kernel loading, Device Tree, root filesystem mounting, service startup, or the application itself. Debug by locating the last successful stage.”

## 01:25–01:32 — Section 8: IoT

[Show the IoT architecture.]

“An IoT system includes the device, its network, a messaging protocol, a gateway or cloud service, and an application. MQTT uses publish and subscribe through a broker. HTTP is common where request-response services are appropriate.”

“Consider an ESP32 reading a temperature sensor. It validates the sample, connects to Wi-Fi, authenticates, and publishes a compact message. A dashboard stores and plots data and may raise an alert.”

“The important design question is what happens when the network is unavailable. A local safety or control function should not depend on a cloud round trip unless the system was specifically designed and validated for that dependency.”

“IoT products need secure provisioning, identity, access control, monitoring, update support, and a plan for decommissioning. A classroom demo can connect to a broker; a product has to be operated and maintained for years.”

[Ask the room.]

“If the dashboard has not received a reading for fifteen minutes, should it show zero? No. It should show stale or missing data clearly. A missing measurement is not the same thing as a measurement of zero.”

## 01:32–01:38 — Section 9: Automotive systems

[Show automotive slides.]

“A vehicle is a network of embedded systems. Different ECUs may manage powertrain, body electronics, braking, steering, battery, infotainment, and assistance features. They communicate over networks such as CAN, CAN FD, and automotive Ethernet.”

“In an electric vehicle, a battery management system monitors cell conditions and coordinates limits with charging and propulsion. An inverter and motor controller manage power conversion and motion. Thermal management and fault handling matter as well.”

“ADAS combines sensor input and computation to support the driver. Because behavior spans several controllers and sensors, requirements, integration tests, diagnostics, safety, and cybersecurity are system-wide concerns.”

“An ECU is not isolated from the rest of the vehicle. A changed message rate or incorrect value can affect another controller. That is why automotive engineering depends on disciplined requirements and validation.”

## 01:38–01:46 — Section 10: Safety and security

[Show safety and security slides.]

“Reliability, functional safety, and cybersecurity are related but not identical. Functional safety addresses hazards caused by malfunction. Cybersecurity addresses malicious threats. A product may need to handle both.”

“A watchdog detects some hangs and can trigger reset, but it does not prove the system is safe. We must decide what the system does after reset, whether the outputs are safe during startup, and how evidence about a fault is retained.”

“Secure boot verifies software before it runs. Firmware updates need authenticity and integrity checks, and they must handle power loss during installation. Recovery is part of the update design.”

“Fault handling can validate sensor ranges, detect missing messages, record useful fault information, and move toward a defined safe state where possible. Testing should include faults, not just the normal happy path.”

[Ask a scenario.]

“Suppose power fails halfway through an update. What would a robust device do at the next boot? A common design keeps a known-good image or uses an update scheme that can recover safely. The exact answer depends on the hardware and risk.”

## 01:46–01:52 — Section 11: Emerging technologies

[Show emerging technologies slides.]

“Edge AI runs inference near the sensor. TinyML aims to fit useful models into constrained devices. It can support local classification or anomaly detection, but it also adds data collection, model validation, memory, compute, and power constraints.”

“An FPGA provides reconfigurable digital logic for parallel operations or custom interfaces. RISC-V is an open instruction-set architecture, but specific cores differ in performance, peripherals, tools, and ecosystem.”

“Robotics combines sensors, estimation, control loops, motors, communication, and physical safety. A digital twin links a model with information from a physical product. In all these cases, ask what requirement the technology solves and how we will test it.”

[Ask students to choose one technology and give the measurable problem it might solve.]

## 01:52–02:12 — Section 12: Demonstrations

### Demo 1: GPIO and interrupt — 7 minutes

[Connect or reveal the board.]

“Before I run this, what do you predict will happen when I press the button? Watch the LED, but also think about the signal path.”

[Run the demo.]

“The input pin changes level, the firmware detects the event, and the output pin changes. A mechanical button can bounce, so one press may produce several rapid transitions. Debouncing filters that behavior.”

“If polling is used, the program repeatedly checks the input. With an interrupt, the pin event requests service. The interrupt handler should do only short, bounded work and signal the rest of the program.”

### Demo 2: PWM — 6 minutes

“Now I will change duty cycle. Predict what you expect before looking at the LED or waveform.”

[Change duty cycle; show oscilloscope or logic analyzer if available.]

“The signal switches between high and low. Duty cycle is the proportion of a period spent high. The load and driver turn that switching signal into a physical effect. For a motor, its electrical and mechanical characteristics matter.”

### Demo 3: Sensor and communication — 7 minutes

“This last example reads a sensor and prints a value. First, we should ask whether the reading is valid. Then we can see how bytes move over I²C or SPI and how a UART console exposes the result.”

[Show the live read or backup capture.]

“If the sensor disconnects, we should not silently treat an invalid value as correct. The software needs an error path and the product needs a defined behavior.”

[If a demo fails, say:]

“The live setup did not produce the expected evidence, so I’m switching to the known-good capture. That is also part of engineering: preserve a reproducible result, isolate the fault, and avoid making claims that the evidence does not support.”

## 02:12–02:17 — Section 13: Career guidance

[Show the roadmap.]

“If you are starting out, build skills in layers. First strengthen C, pointers, data representation, basic circuits, voltage levels, and reading datasheets. Then practice GPIO, timers, interrupts, ADC, PWM, and serial interfaces.”

“After that, build a project that has a clear requirement and test evidence. Add an RTOS or Linux when the project needs it. Keep your code in version control and write down what you tested.”

“When you show a project to an employer or instructor, explain the problem, architecture, difficult bug, evidence, and limitation. A modest project you understand deeply is more convincing than a copied demo with many features.”

[Ask students to write one project they could complete in a month. Take two examples.]

## 02:17–02:34 — Technical deep dives

[The next slides add worked engineering reasoning after the first pass through all 13 topics. Keep each one to about one minute. Do not read every card; select the main trade-off and let students work the prompt.]

“Now we are going to do a second pass, this time using concrete design situations. These are not extra vocabulary slides. Each one asks you to make an engineering decision and name the evidence you would collect.”

“Start with requirements. Replace the phrase ‘responds quickly’ with a deadline and a measurable test. Next, trace a GPIO write from the register through the peripheral and pin to the load. If the value changes but the pin does not, debug the clock, pin function, and board wiring before rewriting the application.”

“In C, volatile affects compiler assumptions, but a read-modify-write can still race with an interrupt. For communication, debug voltage, wiring, framing, and waveforms before changing application logic. For the fan, remember that sampling, filtering, hysteresis, and motor response each add delay.”

“For the RTOS example, execution time is only part of response time. Blocking on a mutex or peripheral can make a short task miss its deadline. In Linux, follow the path from application interface through kernel driver to hardware, and check that the boot artifacts and root filesystem match the board.”

“For IoT, make messages interpretable and make stale data visible. In automotive systems, define signal units, timing, validity, timeout, and fallback behavior between controllers. For secure updates, plan for interrupted power and retain a recovery path.”

“For edge AI, model accuracy is only one metric; check memory, energy, latency, data coverage, and fallback behavior. For demonstrations, state exactly what one observation proves and what it does not. For a portfolio project, include reproducible setup and test evidence. Finally, bring the fan system together: requirements, architecture, timing, fault handling, and verification should tell one consistent story.”

[Save three or four minutes for students to work in pairs on the final deep-dive fault prompt. Take two short answers.]

## 02:34–02:39 — Synthesis

“Let us pull the seminar together. A sensor generates a physical signal. The hardware conditions and samples it. Firmware validates the reading and schedules work. A protocol moves information when needed. A driver powers the actuator. Tests measure the behavior, and fault handling defines what happens when something goes wrong.”

“Choose bare metal, RTOS, Linux, or a hybrid from the requirements. The processor is one decision inside the system design, not the goal by itself.”

## 02:39–02:47 — Interactive quiz

[Open the quiz slide. Give students two minutes to answer independently or in pairs.]

“Use the quiz to check your reasoning, not your memory. For each answer, try to explain why it is right and why one alternative is wrong.”

[After the quiz, review the answer explanations.]

“Remember three ideas from the quiz: real-time correctness includes timing; volatile is not synchronization; and a motor needs an appropriate driver. These are small statements with large consequences in real designs.”

## 02:47–03:00 — Questions and close

[Show the discussion slide.]

“We have reached the end of the main seminar. What would you like to build or understand next? Which part felt most difficult: C, electronics, timing, communication, or debugging?”

[Take questions. If no one starts, ask which device they would like to reverse engineer.]

“Here is the practical next step: build a small sensor monitor. Write one testable requirement, read the sensor, display a value, and define what should happen if the sensor fails. Then document the wiring, code, tests, and what you learned.”

“Thank you for participating. The main idea is that embedded engineering connects software to physical behavior. Start with requirements, understand the hardware path, measure the result, and plan for faults.”

## 150-minute delivery option

For a 2.5-hour session, use this compressed schedule. It preserves all 13 subject areas and the core engineering deep dives while shortening examples and discussion.

| Clock | Duration | Segment |
|---|---:|---|
| 00:00–00:03 | 3 min | Welcome |
| 00:03–00:10 | 7 min | Fundamentals |
| 00:10–00:22 | 12 min | Microcontroller architecture |
| 00:22–00:30 | 8 min | Embedded C |
| 00:30–00:40 | 10 min | Communication protocols |
| 00:40–00:47 | 7 min | Hardware interfacing |
| 00:47–00:52 | 5 min | Break |
| 00:52–01:03 | 11 min | RTOS |
| 01:03–01:13 | 10 min | Embedded Linux |
| 01:13–01:19 | 6 min | IoT |
| 01:19–01:24 | 5 min | Automotive |
| 01:24–01:31 | 7 min | Safety and security |
| 01:31–01:35 | 4 min | Emerging technologies |
| 01:35–01:47 | 12 min | Two demonstrations |
| 01:47–01:52 | 5 min | Career guidance |
| 01:52–02:08 | 16 min | Deep dives: select eight of the thirteen, based on the audience |
| 02:08–02:12 | 4 min | Synthesis |
| 02:12–02:20 | 8 min | Quiz |
| 02:20–02:30 | 10 min | Questions and close |

For each omitted deep-dive slide, leave it available in the webpage for students to explore after the seminar. Keep the requirement, hardware-interface, RTOS/Linux, safety/update, and final design-review explanations in the live session.

## Presenter checklist

- [ ] Open the correct HTML file and test fullscreen, navigation, and quiz.
- [ ] Confirm the room has display audio only if the demo needs it.
- [ ] Test board, power, cables, code, serial terminal, and sensor.
- [ ] Prepare a known-good backup image or recording.
- [ ] Keep the example fan-control system visible as the thread connecting topics.
- [ ] Leave pauses after questions; students need time to think.
- [ ] State clearly when a diagram is conceptual and when behavior depends on the exact chip.
- [ ] Finish with a measurable project suggestion and invite questions.
