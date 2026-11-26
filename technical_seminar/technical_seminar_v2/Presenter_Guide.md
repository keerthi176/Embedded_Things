# Presenter Guide

## Preparation checklist

Before presenting, fill in only details you can verify in `refrigeration_case_study_notes.md`. Bring an architecture diagram, GUI screenshot, refrigeration-cycle diagram, control-loop diagram, and one real debugging story if available. Label every result as simulation, bench test, or physical deployment. If a detail is unknown, say so and use the placeholder rather than imply it was implemented.

## Suggested pacing (100 minutes)

| Segment | Time | Slides |
|---|---:|---|
| Framing and embedded fundamentals | 12 min | 1–5 |
| Product path, skills, coursework translation | 12 min | 6–8, 17 |
| PID, signals, timing and failure handling | 14 min | 9–14 |
| Industrial refrigeration project | 20 min | 19–30 |
| Five-team R&D design challenge | 15 min | 31–32 |
| AI, tools and technical demonstration | 10 min | 33–36 |
| Protocol explanation and interactive wire model | 10 min | 40–45 |
| Quiz, student projects and Q&A | 17 min | 16–18, 37–39 |

The webpage timer is set to 15 minutes for the challenge. Use the PID sliders and waveform explorer as discussion prompts. Their outputs are illustrative and are not a model of the presenter’s plant.

## Slide-by-slide cues

1. **From MCU to product.** Set the expectation: physical product behavior, not a component catalogue.
2. **Learning outcomes.** Ask students what they already built and how they tested it.
3. **Embedded definition.** Trace input, compute, output. Point out constraints and the specific product function.
4. **MCU vs MPU.** Explain that the product requirements drive the choice; a system can combine both.
5. **Industry skills.** Define skill as a repeatable action with evidence. Give examples from a lab students know.
6. **Product journey.** Follow one requirement through architecture, prototype, verification, validation, release, and learning.
7. **Refrigeration requirement.** Distinguish customer need from measurable system requirement.
8. **Coursework to practice.** Use the table to connect marks to artifacts, not to dismiss theory.
9–10. **PID.** Define error and control output. Ask students to predict overshoot and integral windup before using the interactive tuning view. Clarify that the slider is qualitative.
11–12. **Sampling and signals.** Identify sampling rate, aliasing, filtering, quantization, and filter delay. Ask what information was lost before filtering.
13–14. **Timing and robustness.** Work through release jitter, execution time, bus delays, deadlines, timeouts, and fault response.
15. **Five-team challenge.** Assign the five roles, give the shared context, start the timer, and ask for justified decisions.
16. **Quick check.** Ask students to answer before revealing feedback.
17. **Project.** Recommend a small end-to-end portfolio project with a testable scope.
18. **Coursework to industry skill.** Map theory to a measured artifact, test, and documented limits.
19. **Bare-metal.** Explain startup, vector table, main loop, polling, interrupts, and memory-mapped I/O.
20. **RTOS.** Discuss task priority, synchronization primitives, ISR-to-task communication, and deadline analysis.
21. **Embedded Linux.** Trace bootloader, kernel/device tree, root filesystem, user-space service, and GUI.
22. **Execution model choice.** Compare constraints and explain why the same product can contain MCU and MPU software.
23. **Assembly.** Show a compiler-generated example from the actual target if available. Name architecture, compiler, optimization, and ABI.
24. **Register-level code.** Use the vendor reference manual. Do not put an unverified register address on screen.
25. **Refrigeration case study.** State what the actual project did and what problem it addressed. Fill in verified data only.
26. **Thermodynamic cycle.** Trace evaporator → compressor → condenser → expansion valve → evaporator. Define the model assumptions.
27. **Architecture.** Separate physical process, control, supervisory logic, and GUI/data layers.
28. **PID and protections.** Explain sample interval, output bounds, anti-windup, minimum compressor timing, defrost, and safe states.
29. **GUI.** Discuss current temperature, setpoint, trend, alarms, status, and data logging. Keep UI failures separate from control safety.
30. **Debugging scenario.** Ask for likely causes before presenting the systematic test sequence. Share a real debug story only if verified.
31–32. **R&D challenge.** Five teams produce a conceptual design. Inject one fault. Require pass criteria and a clear safe response.
33–34. **Embedded AI.** Separate training from inference. Discuss edge constraints and conventional protection logic that remains authoritative.
35. **Tools.** Mark which items are examples and which were actually used in the case study. Check compatibility with exact targets.
36. **Technical demonstration.** If a simulation is available, vary setpoint or heat load. Label it as simulation and compare prediction with response.
37. **Marks to evidence.** Ask students what artifact would convince a reviewer.
38. **Quiz.** Use the answer key; accept other answers when the reasoning is sound.
39. **Prepare project evidence.** Ask the presenter to identify verified architecture, GUI, cycle, control, tools, and debug artifacts; separate simulation from hardware.
40. **Communication protocols.** Compare UART, I²C, SPI, and CAN by wires, roles, timing, topology, and failure behavior.
41. **Interactive protocol model.** Let students change a payload or bus setting. Advance one transaction stage at a time, then inject a mismatch and ask them to predict the trace.
42. **UART.** Trace idle, start, data, optional parity, stop; distinguish UART framing from RS-232/RS-485 electrical layers.
43. **I²C.** Trace START, address plus direction, ninth-clock ACK/NACK, data, and STOP. Discuss pull-ups and bus recovery.
44. **SPI.** Identify SCLK, MOSI, MISO, CS; compare CPOL/CPHA and simultaneous shift behavior.
45. **CAN.** Explain message IDs and dominant/recessive arbitration, ACK meaning, error handling, and bus termination.
46. **Close.** Repeat the central message: complete-system thinking and reliable evidence.

## Questions to invite

- Which constraint would change your MCU/MPU choice?
- What is the highest meaningful signal frequency and what sample rate is justified?
- Which layer must continue safe operation if the GUI or network stops?
- What evidence would distinguish a sensor problem from a control problem?
- Which AI suggestion is useful, and which decisions must remain bounded by conventional protection?
