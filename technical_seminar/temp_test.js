
    /* =========================================================
       1. UART 16x Oversampling & Frame Generator
       ========================================================= */
    let uartSampleStep = 0;

    function renderUartFrame() {
      const charInput = document.getElementById('uartCharInput').value || 'A';
      const asciiCode = charInput.charCodeAt(0);
      const baud = parseInt(document.getElementById('uartBaudSelect').value);
      const parity = document.getElementById('uartParitySelect').value;

      const tBitUs = (1000000 / baud).toFixed(2);
      document.getElementById('uartHexDisplay').textContent = `Character: '${charInput}' (ASCII 0x${asciiCode.toString(16).toUpperCase()} / Binary: ${asciiCode.toString(2).padStart(8, '0')}b)`;
      document.getElementById('uartTimingDisplay').textContent = `Bit Duration: ${tBitUs} µs`;

      const frameContainer = document.getElementById('uartFrameDisplay');
      frameContainer.innerHTML = '';

      // IDLE Bit
      const idleCell = createBitCell('1', 'IDLE', '');
      frameContainer.appendChild(idleCell);

      // START Bit (always 0)
      const startCell = createBitCell('0', 'START', 'start-bit');
      frameContainer.appendChild(startCell);

      // 8 Data Bits (LSB first)
      let onesCount = 0;
      for (let i = 0; i < 8; i++) {
        const bitVal = (asciiCode >> i) & 1;
        if (bitVal === 1) onesCount++;
        const dataCell = createBitCell(bitVal.toString(), `D${i}`, '');
        frameContainer.appendChild(dataCell);
      }

      // Parity Bit (Optional)
      if (parity === 'even') {
        const parityVal = (onesCount % 2 === 0) ? '0' : '1';
        frameContainer.appendChild(createBitCell(parityVal, 'PARITY', 'parity-bit'));
      } else if (parity === 'odd') {
        const parityVal = (onesCount % 2 === 0) ? '1' : '0';
        frameContainer.appendChild(createBitCell(parityVal, 'PARITY', 'parity-bit'));
      }

      // STOP Bit (always 1)
      const stopCell = createBitCell('1', 'STOP', 'stop-bit');
      frameContainer.appendChild(stopCell);
    }

    function createBitCell(val, name, extraClass) {
      const div = document.createElement('div');
      div.className = `bit-cell ${extraClass}`;
      div.innerHTML = `<span class="bit-val">${val}</span><span class="bit-name">${name}</span>`;
      return div;
    }

    function stepUartSample() {
      const cells = document.querySelectorAll('.bit-cell');
      if (cells.length === 0) return;

      cells.forEach(c => c.classList.remove('active-sample'));
      uartSampleStep = (uartSampleStep + 1) % cells.length;
      cells[uartSampleStep].classList.add('active-sample');

      const name = cells[uartSampleStep].querySelector('.bit-name').textContent;
      const val = cells[uartSampleStep].querySelector('.bit-val').textContent;
      const statusEl = document.getElementById('uartSampleStatus');

      if (name === 'START') {
        statusEl.innerHTML = `<span style="color:#FBBF24;">Falling edge detected!</span> 16× timer synchronizes to center tick 8. Start bit validated as 0.`;
      } else if (name === 'STOP') {
        statusEl.innerHTML = `<span style="color:#34D399;">Stop bit sampled HIGH (1).</span> Frame validated without Framing Error (FE=0). Byte pushed to RX buffer / DMA.`;
      } else if (name === 'IDLE') {
        statusEl.innerHTML = `Bus in quiescent state (Line biased HIGH at VCC). Waiting for next start bit falling edge.`;
      } else {
        statusEl.innerHTML = `Sampling <strong>${name}</strong> at tick 8: Bit Value = <strong style="color:#22D3EE;">${val}</strong> (3-sample majority vote verified).`;
      }
    }

    function resetUartSim() {
      uartSampleStep = 0;
      renderUartFrame();
      document.getElementById('uartSampleStatus').textContent = 'Receiver idling on high line (1). Click "Step 16× Sampling Clock" to advance.';
    }

    document.getElementById('uartCharInput').addEventListener('input', renderUartFrame);
    document.getElementById('uartBaudSelect').addEventListener('change', renderUartFrame);
    document.getElementById('uartParitySelect').addEventListener('change', renderUartFrame);

    /* =========================================================
       2. SPI Mode Waveform Canvas
       ========================================================= */
    function updateSpiDiagram() {
      const mode = parseInt(document.getElementById('spiModeSelect').value);
      const canvas = document.getElementById('spiCanvas');
      const ctx = canvas.getContext('2d');
      const descEl = document.getElementById('spiModeDesc');

      const width = canvas.width;
      const height = canvas.height;
      ctx.clearRect(0, 0, width, height);

      // Background grid
      ctx.strokeStyle = '#1E293B';
      ctx.lineWidth = 1;
      for (let x = 60; x < width; x += 50) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }

      const cpol = (mode === 2 || mode === 3) ? 1 : 0;
      const cpha = (mode === 1 || mode === 3) ? 1 : 0;

      // Labels
      ctx.fillStyle = '#94A3B8';
      ctx.font = '12px monospace';
      ctx.fillText('CS_N', 10, 35);
      ctx.fillText('SCK', 15, 85);
      ctx.fillText('MOSI', 10, 140);
      ctx.fillText('SAMPLE', 5, 185);

      // Draw CS Line (Active LOW)
      ctx.strokeStyle = '#F43F5E';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(60, 20);
      ctx.lineTo(80, 20);
      ctx.lineTo(80, 45);
      ctx.lineTo(450, 45);
      ctx.lineTo(450, 20);
      ctx.lineTo(490, 20);
      ctx.stroke();

      // Draw SCK Clock
      ctx.strokeStyle = '#06B6D4';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      let clkYBase = (cpol === 0) ? 95 : 70;
      let clkYActive = (cpol === 0) ? 70 : 95;

      ctx.moveTo(60, clkYBase);
      ctx.lineTo(100, clkYBase);

      let edgePositions = [];
      let curX = 100;
      for (let i = 0; i < 6; i++) {
        ctx.lineTo(curX, clkYActive);
        edgePositions.push({ x: curX, type: (cpol === 0) ? 'rise' : 'fall' });
        curX += 25;
        ctx.lineTo(curX, clkYActive);
        ctx.lineTo(curX, clkYBase);
        edgePositions.push({ x: curX, type: (cpol === 0) ? 'fall' : 'rise' });
        curX += 25;
        ctx.lineTo(curX, clkYBase);
      }
      ctx.lineTo(490, clkYBase);
      ctx.stroke();

      // Draw Data Line (MOSI)
      ctx.strokeStyle = '#10B981';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(60, 140);
      ctx.lineTo(90, 140);

      // Data toggle
      let dataBits = [1, 0, 1, 1, 0, 1];
      for (let i = 0; i < dataBits.length; i++) {
        let bitY = (dataBits[i] === 1) ? 125 : 155;
        let startX = 90 + (i * 50);
        ctx.lineTo(startX, bitY);
        ctx.lineTo(startX + 50, bitY);
      }
      ctx.lineTo(490, 140);
      ctx.stroke();

      // Highlight Sample Points
      ctx.fillStyle = '#F59E0B';
      for (let i = 0; i < 6; i++) {
        let targetEdgeIdx = (cpha === 0) ? (i * 2) : (i * 2 + 1);
        if (targetEdgeIdx < edgePositions.length) {
          let ptX = edgePositions[targetEdgeIdx].x;
          ctx.beginPath();
          ctx.arc(ptX, 180, 5, 0, Math.PI * 2);
          ctx.fill();

          // Dotted drop line
          ctx.strokeStyle = 'rgba(245, 158, 11, 0.5)';
          ctx.setLineDash([3, 3]);
          ctx.beginPath();
          ctx.moveTo(ptX, 45);
          ctx.lineTo(ptX, 180);
          ctx.stroke();
          ctx.setLineDash([]);
        }
      }

      // Update descriptive text
      if (mode === 0) {
        descEl.innerHTML = `<strong>Mode 0 (CPOL=0, CPHA=0):</strong> Clock idles LOW. Data is sampled on the <span style="color:#22D3EE;">1st (Rising) edge</span> and changes on the <span style="color:#F43F5E;">2nd (Falling) edge</span>. Most common default across flash chips and sensors.`;
      } else if (mode === 1) {
        descEl.innerHTML = `<strong>Mode 1 (CPOL=0, CPHA=1):</strong> Clock idles LOW. Data setup occurs on the <span style="color:#22D3EE;">1st (Rising) edge</span> and data is sampled on the <span style="color:#F43F5E;">2nd (Falling) edge</span>.`;
      } else if (mode === 2) {
        descEl.innerHTML = `<strong>Mode 2 (CPOL=1, CPHA=0):</strong> Clock idles HIGH. Data is sampled on the <span style="color:#F43F5E;">1st (Falling) edge</span> and toggled on the <span style="color:#22D3EE;">2nd (Rising) edge</span>.`;
      } else {
        descEl.innerHTML = `<strong>Mode 3 (CPOL=1, CPHA=1):</strong> Clock idles HIGH. Data setup occurs on the <span style="color:#F43F5E;">1st (Falling) edge</span> and data is sampled on the <span style="color:#22D3EE;">2nd (Rising) edge</span>.`;
      }
    }

    /* =========================================================
       3. CAN Non-Destructive Arbitration Engine
       ========================================================= */
    function startCanArbitration() {
      const nodeAStr = document.getElementById('canNodeA').value.trim();
      const nodeBStr = document.getElementById('canNodeB').value.trim();

      const idA = parseInt(nodeAStr, 16);
      const idB = parseInt(nodeBStr, 16);

      if (isNaN(idA) || isNaN(idB)) {
        alert("Please enter valid hexadecimal IDs (e.g., 0x120)");
        return;
      }

      const binA = (idA & 0x7FF).toString(2).padStart(11, '0');
      const binB = (idB & 0x7FF).toString(2).padStart(11, '0');

      let outputHtml = `<div style="margin-bottom:0.75rem; color:#A5B4FC;"><strong>CAN CSMA/CD Arbitration Field (11-bit ID MSB First):</strong></div>`;
      outputHtml += `<table class="tech-table" style="font-size:0.84rem;"><thead><tr><th>Bit Position</th><th>Node A (0x${idA.toString(16).toUpperCase()})</th><th>Node B (0x${idB.toString(16).toUpperCase()})</th><th>Physical Bus State</th><th>Arbitration Result</th></tr></thead><tbody>`;

      let lostNode = null;
      let lostBitIndex = -1;

      for (let i = 0; i < 11; i++) {
        const bitA = binA[i];
        const bitB = binB[i];

        // 0 is Dominant, 1 is Recessive
        const busBit = (bitA === '0' || bitB === '0') ? '0' : '1';
        let rowClass = "";
        let resultComment = "Arbitration in progress...";

        if (lostNode === null) {
          if (bitA !== bitB) {
            if (bitA === '0' && bitB === '1') {
              lostNode = 'Node B';
              lostBitIndex = i;
              resultComment = `<span style="color:#F43F5E; font-weight:bold;">Node B lost arbitration!</span> (Transmitted 1, sensed 0). Node B stops transmitting instantly!`;
              rowClass = 'background: rgba(244, 63, 94, 0.15);';
            } else {
              lostNode = 'Node A';
              lostBitIndex = i;
              resultComment = `<span style="color:#F43F5E; font-weight:bold;">Node A lost arbitration!</span> (Transmitted 1, sensed 0). Node A stops transmitting instantly!`;
              rowClass = 'background: rgba(244, 63, 94, 0.15);';
            }
          } else {
            resultComment = `Both sent ${bitA}. Matched.`;
          }
        } else {
          resultComment = `<span style="color:#64748B;">Back-off: Only winner transmitting.</span>`;
        }

        outputHtml += `<tr style="${rowClass}">
          <td>ID Bit ${10 - i}</td>
          <td style="color:${bitA==='0'?'#F43F5E':'#10B981'}; font-weight:bold;">${bitA} (${bitA==='0'?'Dom':'Rec'})</td>
          <td style="color:${bitB==='0'?'#F43F5E':'#10B981'}; font-weight:bold;">${bitB} (${bitB==='0'?'Dom':'Rec'})</td>
          <td style="color:${busBit==='0'?'#F43F5E':'#10B981'}; font-weight:bold;">${busBit} (${busBit==='0'?'DOMINANT':'RECESSIVE'})</td>
          <td>${resultComment}</td>
        </tr>`;
      }

      outputHtml += `</tbody></table>`;

      if (idA === idB) {
        outputHtml += `<div style="margin-top:1rem; color:#F59E0B; font-weight:bold;">⚠️ Identical Identifier Collision! Both nodes transmitted the exact same ID. In CAN, two nodes must NEVER share the same ID, otherwise both transmit data field simultaneously causing bit errors during CRC!</div>`;
      } else {
        const winner = (idA < idB) ? 'Node A (Lower Numerical ID = Higher Priority)' : 'Node B (Lower Numerical ID = Higher Priority)';
        outputHtml += `<div style="margin-top:1rem; padding:0.75rem; background:#0B1120; border-radius:6px; color:#34D399; font-weight:bold;">
          🏆 Winner: ${winner}. Node with lower binary/hex value claims exclusive control of the bus without 1 microsecond of lost bus bandwidth!
        </div>`;
      }

      document.getElementById('canArbOutput').innerHTML = outputHtml;
    }

    function resetCanArbitration() {
      document.getElementById('canArbOutput').innerHTML = `Click <strong>"Run Arbitration Race"</strong> to step through the 11-bit Identifier field bit-by-bit and observe the exact clock tick where one node gracefully backs off!`;
    }

    /* =========================================================
       4. Active Filter Calculator & Waveform Canvas
       ========================================================= */
    function updateFilterCalc() {
      const rKOhm = parseFloat(document.getElementById('filterR').value);
      const cNf = parseFloat(document.getElementById('filterC').value);

      document.getElementById('filterRVal').textContent = `${rKOhm} kΩ`;
      document.getElementById('filterCVal').textContent = `${cNf} nF`;

      const rOhms = rKOhm * 1000;
      const cFarads = cNf * 1e-9;
      const fcHz = 1 / (2 * Math.PI * rOhms * cFarads);

      if (fcHz >= 1000) {
        document.getElementById('filterFcDisplay').textContent = `${(fcHz / 1000).toFixed(2)} kHz`;
      } else {
        document.getElementById('filterFcDisplay').textContent = `${fcHz.toFixed(1)} Hz`;
      }

      drawFilterWaveforms(fcHz);
    }

    function drawFilterWaveforms(fc) {
      const canvas = document.getElementById('filterCanvas');
      const ctx = canvas.getContext('2d');
      const w = canvas.width;
      const h = canvas.height;

      ctx.clearRect(0, 0, w, h);

      // Grid
      ctx.strokeStyle = '#1E293B';
      ctx.lineWidth = 1;
      for (let y = 20; y < h; y += 40) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(w, y);
        ctx.stroke();
      }

      // Time parameters
      const fSig = 20; // 20 Hz clean sensor signal
      const fNoise = 400; // 400 Hz EMI noise
      const midY = h / 2;

      // Draw Unfiltered Noisy Signal (Red)
      ctx.strokeStyle = '#F43F5E';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      for (let x = 0; x < w; x++) {
        let t = x / 100;
        let ySig = Math.sin(2 * Math.PI * fSig * t * 0.05) * 50;
        let yNoise = Math.sin(2 * Math.PI * fNoise * t * 0.05) * 20;
        let yTotal = midY - (ySig + yNoise);
        if (x === 0) ctx.moveTo(x, yTotal);
        else ctx.lineTo(x, yTotal);
      }
      ctx.stroke();

      // Attenuation factor based on fc
      // Low pass filter transfer function: H(f) = 1 / sqrt(1 + (f / fc)^2)
      let noiseAtten = 1 / Math.sqrt(1 + Math.pow(fNoise / fc, 2));
      let sigAtten = 1 / Math.sqrt(1 + Math.pow(fSig / fc, 2));

      // Draw Filtered Clean Signal (Green)
      ctx.strokeStyle = '#10B981';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      for (let x = 0; x < w; x++) {
        let t = x / 100;
        let ySig = Math.sin(2 * Math.PI * fSig * t * 0.05) * (50 * sigAtten);
        let yNoise = Math.sin(2 * Math.PI * fNoise * t * 0.05) * (20 * noiseAtten);
        let yTotal = midY - (ySig + yNoise);
        if (x === 0) ctx.moveTo(x, yTotal);
        else ctx.lineTo(x, yTotal);
      }
      ctx.stroke();
    }

    /* =========================================================
       5. H-Bridge Interactive Simulator
       ========================================================= */
    function setHBridge(state) {
      const q1 = document.getElementById('q1Status');
      const q2 = document.getElementById('q2Status');
      const q3 = document.getElementById('q3Status');
      const q4 = document.getElementById('q4Status');
      const motorDisp = document.getElementById('motorTerminalDisplay');
      const title = document.getElementById('hbridgeExplainTitle');
      const body = document.getElementById('hbridgeExplainBody');

      // Reset styles
      [q1, q2, q3, q4].forEach(el => {
        el.style.borderColor = '#334155';
        el.style.background = '#0F172A';
        el.style.color = '#94A3B8';
      });

      if (state === 'forward') {
        q1.textContent = 'Q1 (High L): ON (Active)';
        q1.style.borderColor = '#10B981';
        q1.style.background = 'rgba(16, 185, 129, 0.2)';
        q1.style.color = '#34D399';

        q4.textContent = 'Q4 (Low R): ON (Active)';
        q4.style.borderColor = '#10B981';
        q4.style.background = 'rgba(16, 185, 129, 0.2)';
        q4.style.color = '#34D399';

        q2.textContent = 'Q2: OFF';
        q3.textContent = 'Q3: OFF';

        motorDisp.textContent = '⚡ MOTOR: FORWARD ROTATION (CW)';
        motorDisp.style.borderColor = '#10B981';
        motorDisp.style.background = 'rgba(16, 185, 129, 0.15)';

        title.textContent = 'State: Forward Drive (Q1 + Q4 Energized)';
        body.textContent = 'Current flows from +V_BUS through high-side MOSFET Q1, across the motor windings from Left to Right, and through low-side MOSFET Q4 to GND. The motor rotates clockwise with maximum torque.';
      } else if (state === 'reverse') {
        q2.textContent = 'Q2 (High R): ON (Active)';
        q2.style.borderColor = '#06B6D4';
        q2.style.background = 'rgba(6, 182, 212, 0.2)';
        q2.style.color = '#22D3EE';

        q3.textContent = 'Q3 (Low L): ON (Active)';
        q3.style.borderColor = '#06B6D4';
        q3.style.background = 'rgba(6, 182, 212, 0.2)';
        q3.style.color = '#22D3EE';

        q1.textContent = 'Q1: OFF';
        q4.textContent = 'Q4: OFF';

        motorDisp.textContent = '⚡ MOTOR: REVERSE ROTATION (CCW)';
        motorDisp.style.borderColor = '#06B6D4';
        motorDisp.style.background = 'rgba(6, 182, 212, 0.15)';

        title.textContent = 'State: Reverse Drive (Q2 + Q3 Energized)';
        body.textContent = 'Polarity across the motor is flipped. Current flows from +V_BUS through high-side MOSFET Q2, across the motor from Right to Left, and returns through Q3 to GND. Motor spins counter-clockwise.';
      } else if (state === 'brake') {
        q3.textContent = 'Q3 (Low L): ON (Brake)';
        q3.style.borderColor = '#F59E0B';
        q3.style.background = 'rgba(245, 158, 11, 0.2)';
        q3.style.color = '#FBBF24';

        q4.textContent = 'Q4 (Low R): ON (Brake)';
        q4.style.borderColor = '#F59E0B';
        q4.style.background = 'rgba(245, 158, 11, 0.2)';
        q4.style.color = '#FBBF24';

        q1.textContent = 'Q1: OFF';
        q2.textContent = 'Q2: OFF';

        motorDisp.textContent = '🛑 MOTOR: DYNAMIC BRAKE ENGAGED';
        motorDisp.style.borderColor = '#F59E0B';
        motorDisp.style.background = 'rgba(245, 158, 11, 0.15)';

        title.textContent = 'State: Dynamic Electric Braking (Q3 + Q4 Shunted)';
        body.textContent = 'Both low-side MOSFETs are turned ON while high-sides remain OFF. The spinning rotor acts as a generator; shorting its terminals forces counter-electromotive force (Back-EMF) to generate strong opposing mechanical braking torque!';
      } else {
        q1.textContent = 'Q1: OFF';
        q2.textContent = 'Q2: OFF';
        q3.textContent = 'Q3: OFF';
        q4.textContent = 'Q4: OFF';

        motorDisp.textContent = '⚡ MOTOR: STOPPED / COASTING';
        motorDisp.style.borderColor = '#6366F1';
        motorDisp.style.background = 'rgba(99, 102, 241, 0.1)';

        title.textContent = 'State: Coasting / Idle';
        body.textContent = 'All 4 MOSFET gates are de-energized. The motor terminals float freely, allowing the motor to spin down gradually under natural mechanical friction.';
      }
    }

    /* =========================================================
       6. Wireless Protocol Advisor
       ========================================================= */
    function evaluateWirelessStack() {
      const range = document.getElementById('wRange').value;
      const power = document.getElementById('wPower').value;
      const data = document.getElementById('wData').value;
      const output = document.getElementById('wirelessRecommendation');

      if (range === 'long') {
        output.innerHTML = `<strong style="color:#34D399; font-size:1.1rem;">Recommended: LoRa / LoRaWAN (Sub-GHz)</strong><br>
        <span style="color:#CBD5E1;">Your distance (>2 km) requires Sub-GHz Chirp Spread Spectrum modulation. LoRa penetrates dense structures and achieves 10+ km link budgets on microamp power budgets. Ensure payload size matches duty-cycle regional regulations (e.g. 1% duty cycle in EU 868MHz).</span>`;
      } else if (data === 'high') {
        output.innerHTML = `<strong style="color:#FBBF24; font-size:1.1rem;">Recommended: Wi-Fi (802.11 b/g/n / Wi-Fi 6)</strong><br>
        <span style="color:#CBD5E1;">Megabyte streaming and high-speed telemetry cannot fit on BLE or Zigbee. Wi-Fi provides standard TCP/IP network sockets natively. Note: Requires ${power==='coin'?'mains/rechargeable LiPo (Coin cells cannot sustain Wi-Fi's 200mA TX current spikes)':'sufficient power design'}.</span>`;
      } else if (range === 'short' && power === 'coin') {
        output.innerHTML = `<strong style="color:#60A5FA; font-size:1.1rem;">Recommended: BLE 5.x (Bluetooth Low Energy)</strong><br>
        <span style="color:#CBD5E1;">Optimized for ultra-low duty cycles and small packet bursts. Direct pairing with smartphones and tablets out of the box via standard GATT services without requiring external gateways.</span>`;
      } else {
        output.innerHTML = `<strong style="color:#A78BFA; font-size:1.1rem;">Recommended: Zigbee / Thread (IEEE 802.15.4) Mesh</strong><br>
        <span style="color:#CBD5E1;">Medium-range, self-healing multi-hop mesh network. If one node drops, packets automatically re-route through adjacent router nodes to reach the gateway. Ideal for smart buildings and industrial sensor arrays.</span>`;
      }
    }

    /* =========================================================
       7. 15-Question Quiz Generator & Evaluation
       ========================================================= */
    const quizData = [
      {
        q: "In asynchronous UART communication, how does the receiver accurately sample data bits despite minor baud clock drift between devices?",
        opts: [
          "It samples data on an external shared clock wire.",
          "It uses a 16× oversampling clock to detect the falling edge of the Start bit and samples at the center (tick 8).",
          "It waits for an ACK packet after each bit.",
          "It automatically shifts to SPI mode when drift occurs."
        ],
        answer: 1,
        exp: "UART uses a 16× baud rate clock generator. When a falling edge is detected on the RX line (Start bit), a hardware counter validates the Start bit at tick 8, then samples subsequent bits at ticks 7, 8, and 9 using 3-sample majority voting."
      },
      {
        q: "What is the critical hardware reason why an I²C bus requires external pull-up resistors on both SDA and SCL?",
        opts: [
          "To step down 5V signals to 3.3V.",
          "Because I²C drivers use Open-Drain / Open-Collector stages that can only pull lines LOW, relying on resistors to float HIGH.",
          "To terminate differential signal reflections like in CAN.",
          "To provide power to peripheral sensors over the data wire."
        ],
        answer: 1,
        exp: "I²C pins are configured as Open-Drain. When a device transmits '1', it simply releases the line. The external pull-up resistor pulls the bus voltage up to VDD. This allows multi-master Wire-AND arbitration and prevents destructive short circuits when multiple nodes transmit simultaneously."
      },
      {
        q: "In SPI Mode 0, what are the logic states of CPOL (Clock Polarity) and CPHA (Clock Phase)?",
        opts: [
          "CPOL = 0 (Idles LOW), CPHA = 0 (Sampled on 1st/rising edge)",
          "CPOL = 1 (Idles HIGH), CPHA = 0 (Sampled on 1st/falling edge)",
          "CPOL = 0 (Idles LOW), CPHA = 1 (Sampled on 2nd/falling edge)",
          "CPOL = 1 (Idles HIGH), CPHA = 1 (Sampled on 2nd/rising edge)"
        ],
        answer: 0,
        exp: "SPI Mode 0 is CPOL=0 (SCK clock rests LOW when inactive) and CPHA=0 (data is captured on the leading/first clock transition, which is the rising edge)."
      },
      {
        q: "During CAN bus arbitration between two transmitting ECUs, how is collision resolved without destroying data frames?",
        opts: [
          "The transmitter with the higher frequency clock wins the frame.",
          "Dominant bits (Logic 0) overwrite Recessive bits (Logic 1); a node sending a Recessive bit that senses a Dominant bus state immediately yields and backs off.",
          "Both nodes abort transmission and wait a random backoff time like Ethernet CSMA/CD.",
          "The master MCU polls each node to grant permission."
        ],
        answer: 1,
        exp: "CAN uses Non-Destructive Bit-wise Arbitration (CSMA/NBA). Dominant (0) physically overpowers Recessive (1). Lower numerical identifier values have more leading dominant bits, winning priority without dropping a single microsecond of bus bandwidth."
      },
      {
        q: "What fundamental architectural upgrade does CAN FD introduce over classic CAN 2.0B?",
        opts: [
          "Replaces 2-wire copper differential with 4-wire optical fiber.",
          "Increases payload up to 64 bytes and switches to higher bitrates (2-8 Mbps) during the data phase via the BRS bit.",
          "Eliminates the CRC checksum field to save time.",
          "Allows master-slave polling only."
        ],
        answer: 1,
        exp: "CAN FD retains the standard 1 Mbps limit during the arbitration phase (so propagation delay across long bus topologies is maintained), but switches clock speeds via Bit Rate Switch (BRS) to 2-8 Mbps for the data payload, expanding payload size from 8 bytes up to 64 bytes."
      },
      {
        q: "Why are 120 Ω termination resistors strictly placed at the two physical ends of a CAN bus cable?",
        opts: [
          "To limit current from the battery to 10 mA.",
          "To match the characteristic impedance of the twisted-pair cable and eliminate signal reflections.",
          "To step up the differential voltage to 12V.",
          "To provide ESD lightning suppression."
        ],
        answer: 1,
        exp: "At high baud rates, the cable acts as a transmission line. High-speed edges bounce off open cable ends and reflect back, creating destructive interference that corrupts bits. A 120 Ω resistor at each end (yielding a 60 Ω parallel load) absorbs the wave energy."
      },
      {
        q: "In USB 2.0 Full-Speed signaling, what physical mechanism does a device use to announce its presence upon plugging into a Host port?",
        opts: [
          "It pulses the 5V VBUS rail three times.",
          "It pulls the D+ data line HIGH with an internal 1.5 kΩ resistor to 3.3V.",
          "It immediately sends a 'Hello Host' packet at 480 Mbps.",
          "It grounds the D- pin."
        ],
        answer: 1,
        exp: "A USB Full-Speed device (12 Mbps) attaches a 1.5 kΩ pull-up resistor to the D+ line. Low-Speed devices (1.5 Mbps) pull up the D- line instead. The Host senses this voltage divider on its downstream pull-down resistors to detect attachment."
      },
      {
        q: "In embedded systems interfacing with 10/100 Ethernet, what is the primary advantage of RMII over legacy MII?",
        opts: [
          "RMII eliminates the need for an external PHY chip.",
          "RMII reduces the required pin count from 16 pins down to 7-9 pins by multiplexing 2-bit data at 50 MHz.",
          "RMII operates over wireless 2.4 GHz frequencies.",
          "RMII increases maximum cable length from 100 meters to 1 kilometer."
        ],
        answer: 1,
        exp: "RMII (Reduced Media Independent Interface) uses a 50 MHz reference clock and 2-bit wide TX and RX data buses (TXD[1:0], RXD[1:0]), cutting the interface pin count from 16 pins down to just 7-9 pins on the MCU package."
      },
      {
        q: "Why does a relay or solenoid coil require a reverse-biased flyback diode connected across its terminals?",
        opts: [
          "To speed up relay contact closing time.",
          "To safely clamp and recirculate the massive negative inductive kickback voltage spike ($V = -L \frac{di}{dt}$) generated when turning off.",
          "To convert AC current to DC current.",
          "To illuminate an LED indicator."
        ],
        answer: 1,
        exp: "Inductors resist instantaneous changes in current ($V = -L \frac{di}{dt}$). When a driving transistor shuts off, the collapsing magnetic field can produce several hundred volts of reverse spike that exceeds the MOSFET's breakdown rating ($V_{DS(max)}$). The flyback diode safely recirculates current through the coil resistance."
      },
      {
        q: "In an H-bridge motor driver, what dangerous fault occurs if the High-Side and Low-Side MOSFETs of the same half-bridge turn ON simultaneously?",
        opts: [
          "Thermal runaway in the motor rotor.",
          "Shoot-through: A direct dead-short from the power supply rail to GND that destroys the MOSFETs.",
          "The motor spins at twice the rated RPM.",
          "The back-EMF voltage reverses phase."
        ],
        answer: 1,
        exp: "Shoot-through (or cross-conduction) happens when both transistors in a leg conduct simultaneously, shorting VCC directly to GND. To prevent this, MCU PWM timers insert a programmable hardware 'Dead-Time' delay."
      },
      {
        q: "What is the primary function of an Instrumentation Amplifier (In-Amp) in sensor measurement circuits?",
        opts: [
          "To convert analog voltages into binary pulses.",
          "To provide extremely high Common-Mode Rejection Ratio (CMRR) and high balanced input impedance for tiny differential signals (e.g. Wheatstone bridges).",
          "To step down 24V industrial sensor signals to 3.3V.",
          "To oscillate at a fixed carrier frequency."
        ],
        answer: 1,
        exp: "Instrumentation amplifiers (typically built with 3 op-amps) amplify tiny microvolt differential signals from sensor bridges while rejecting common-mode noise and 50/60 Hz mains hum that appears on both inputs equally, offering CMRR often exceeding 100 dB."
      },
      {
        q: "According to the Nyquist-Shannon sampling theorem, what is the required relationship between the sampling rate ($f_s$) and the maximum signal frequency ($f_{max}$)?",
        opts: [
          "$f_s \le f_{max}$",
          "$f_s \ge 2 \times f_{max}$",
          "$f_s = \frac{f_{max}}{4}$",
          "$f_s = \pi \times f_{max}$"
        ],
        answer: 1,
        exp: "The Nyquist sampling criterion states that the sampling frequency must be at least twice the highest frequency component present in the analog signal ($f_s \ge 2 f_{max}$) to avoid aliasing."
      },
      {
        q: "In a bidirectional level shifter circuit using a single N-channel MOSFET between 3.3V and 5V buses, what turns the MOSFET on when the 3.3V side pulls LOW?",
        opts: [
          "An external microcontroller interrupt.",
          "The Gate remains fixed at 3.3V; pulling the Source to 0V makes $V_{GS} = 3.3\text{V} > V_{th}$, fully conducting the channel to pull the 5V Drain down to 0V.",
          "The Drain-Source breakdown avalanche.",
          "The internal pull-up resistor heats up."
        ],
        answer: 1,
        exp: "The MOSFET Gate is permanently biased at 3.3V. When the 3.3V device pulls the line LOW (0V), the Source voltage drops to 0V. Hence, $V_{GS} = 3.3\text{V} - 0\text{V} = 3.3\text{V}$, which exceeds the threshold voltage $V_{th}$ and conducts the channel."
      },
      {
        q: "Which wireless protocol is specifically designed for long-range (2–15 km) low-bandwidth telemetry powered by years of battery life?",
        opts: [
          "Wi-Fi 6 (802.11ax)",
          "LoRa / LoRaWAN (Sub-GHz Chirp Spread Spectrum)",
          "Bluetooth Classic",
          "Ultra-Wideband (UWB)"
        ],
        answer: 1,
        exp: "LoRa uses proprietary Chirp Spread Spectrum (CSS) modulation in Sub-GHz unlicensed bands (868/915 MHz). It can decode signals up to 20 dB below the RF noise floor, achieving 15+ km line-of-sight range with multi-year battery life on low-data sensors."
      },
      {
        q: "What technique is used in advanced stepper motor drivers to eliminate mechanical resonance, reduce vibration, and produce whisper-quiet rotation?",
        opts: [
          "Driving the coils with 120V AC directly.",
          "Microstepping: Controlling dual H-bridge currents with sinusoidal and cosinusoidal PWM waveforms.",
          "Permanently shunting both motor coils to ground.",
          "Increasing the step angle from 1.8° to 90°."
        ],
        answer: 1,
        exp: "Microstepping subdivides full mechanical steps by modulating coil currents using sinusoidal and cosinusoidal PWM duty cycles (e.g. 1/16, 1/64, 1/256 microstepping), rotating the stator magnetic vector smoothly without violent mechanical shock."
      }
    ];

    let userAnswers = {};

    function renderQuiz() {
      const container = document.getElementById('quizContainer');
      container.innerHTML = '';

      quizData.forEach((qObj, qIdx) => {
        const card = document.createElement('div');
        card.className = 'quiz-card';

        let optsHtml = '';
        qObj.opts.forEach((optText, oIdx) => {
          optsHtml += `
            <div class="quiz-opt" id="opt_${qIdx}_${oIdx}" onclick="selectQuizOpt(${qIdx}, ${oIdx})">
              <span style="font-family:var(--font-mono); font-weight:bold; color:var(--text-muted);">${String.fromCharCode(65 + oIdx)}.</span>
              <span>${optText}</span>
            </div>
          `;
        });

        card.innerHTML = `
          <div class="quiz-q-title">
            <span class="quiz-q-num">Q${qIdx + 1}.</span>
            <span>${qObj.q}</span>
          </div>
          <div class="quiz-options">${optsHtml}</div>
          <div class="quiz-explanation" id="exp_${qIdx}">
            <strong>💡 Technical Hardware Explanation:</strong><br>
            ${qObj.exp}
          </div>
        `;

        container.appendChild(card);
      });
    }

    function selectQuizOpt(qIdx, selectedOptIdx) {
      if (userAnswers[qIdx] !== undefined) return; // Prevent re-answering
      userAnswers[qIdx] = selectedOptIdx;

      const qObj = quizData[qIdx];
      const correctIdx = qObj.answer;

      const selectedEl = document.getElementById(`opt_${qIdx}_${selectedOptIdx}`);
      const correctEl = document.getElementById(`opt_${qIdx}_${correctIdx}`);
      const expEl = document.getElementById(`exp_${qIdx}`);

      if (selectedOptIdx === correctIdx) {
        selectedEl.classList.add('correct');
      } else {
        selectedEl.classList.add('incorrect');
        correctEl.classList.add('correct');
      }

      expEl.style.display = 'block';
      updateQuizScore();
    }

    function updateQuizScore() {
      let score = 0;
      let totalAnswered = 0;

      for (let i = 0; i < quizData.length; i++) {
        if (userAnswers[i] !== undefined) {
          totalAnswered++;
          if (userAnswers[i] === quizData[i].answer) {
            score++;
          }
        }
      }

      document.getElementById('quizScoreText').textContent = `${score} / ${quizData.length}`;

      const feedback = document.getElementById('quizFeedbackText');
      if (totalAnswered === quizData.length) {
        const pct = (score / quizData.length) * 100;
        if (pct >= 85) {
          feedback.innerHTML = `<span style="color:#34D399; font-weight:bold;">🏆 Outstanding Mastery! (${pct.toFixed(0)}%)</span> You possess industry-level competence in embedded protocols, signal conditioning, and hardware power drives!`;
        } else if (pct >= 60) {
          feedback.innerHTML = `<span style="color:#FBBF24; font-weight:bold;">⚡ Strong Foundation! (${pct.toFixed(0)}%)</span> Good working grasp of serial buses and motor protection. Review CAN arbitration and op-amp filters.`;
        } else {
          feedback.innerHTML = `<span style="color:#F43F5E; font-weight:bold;">📚 Further Review Advised (${pct.toFixed(0)}%)</span> Review the interactive timing diagrams and circuit protection mechanisms above.`;
        }
      } else {
        feedback.textContent = `Completed ${totalAnswered} of ${quizData.length} questions.`;
      }
    }

    // Initialize all visual components on load
    window.addEventListener('DOMContentLoaded', () => {
      renderUartFrame();
      updateSpiDiagram();
      updateFilterCalc();
      renderQuiz();
    });
  