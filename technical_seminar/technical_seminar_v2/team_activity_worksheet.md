# Industrial Refrigerator Development Challenge

**Duration:** 15 minutes · **Team count:** five · **Build requirement:** none; produce a conceptual design.

## Shared design context

Use the following concepts as inputs to your reasoning: pressure, temperature, enthalpy, cooling capacity, heat rejection, COP, setpoint, measured temperature, error, sensor noise, sample time, compressor minimum ON/OFF time, anti-windup, actuator feedback, and supervisory logic. You may make assumptions, but label them.

## Team roles

1. **Hardware:** propose processor class (MCU, MPU, or both), sensors, actuators, power, and interfaces. Do not invent exact part numbers.
2. **Firmware and Control:** propose sample schedule, PID or hysteresis approach, output limits, anti-windup, compressor constraints, and fault response.
3. **Validation and Testing:** write pass criteria and tests for measurement accuracy, control response, noise, and one injected failure.
4. **System Architecture:** draw the plant → sensor → compute/control → actuator path; show GUI, data logging, communications, and layer boundaries.
5. **Product Management and AI:** state user needs, operating constraints, service/update needs, and one bounded AI use case. Name conventional protections AI cannot override.

For the communication path, each team should choose UART, I²C, SPI, CAN, or a justified alternative. Label the physical wires/signals, endpoints, message format, update rate/deadline, and one detectable link failure. Use `communication_protocols.md` as a reference.

## Conceptual system must include

- Temperature sensors and compute choice (MCU/MPU)
- Compressor, evaporator, condenser, fans, and expansion valve
- Control and supervisory logic, including alarms and defrost status
- GUI concept with temperature, setpoint, trends, alarms, status, and data logging
- Failure handling and one validation plan

## Deliverables

1. One system architecture diagram.
2. Three measurable requirements (temperature behavior, alarm, and fault response).
3. A justified hardware/software decision and named assumptions.
4. One failure injection and safe response.
5. Three tests with pass criteria.
6. One-minute team report: decision, tradeoff, and strongest evidence.

## Failure injection (facilitator selects one)

- Temperature sensor becomes noisy or disconnected.
- Door remains open and cabinet heat load increases.
- Actuator does not follow its command.
- Communication to the GUI/network is lost.

**Prompts:** What does the system detect? What state does it enter? What continues to work? What does the operator see? What log proves the response?
