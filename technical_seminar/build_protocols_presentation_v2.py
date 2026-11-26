import os

output_path = r"E:\Cprogram_learner\Embedded_Things\technical_seminar\embedded_communication_protocols_and_hardware_interfacing.html"

html_content = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Embedded Communication Protocols & Hardware Interfacing — Masterclass</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
:root {
  --bg-base: #0A0E1A;
  --bg-card: rgba(16, 23, 41, 0.85);
  --bg-card-hover: rgba(24, 34, 58, 0.95);
  --bg-subtle: #111827;
  --bg-surface: #1E293B;
  --border: rgba(255, 255, 255, 0.08);
  --border-focus: rgba(99, 102, 241, 0.5);
  
  --primary: #6366F1;
  --primary-glow: rgba(99, 102, 241, 0.35);
  --primary-gradient: linear-gradient(135deg, #6366F1 0%, #8B5CF6 50%, #EC4899 100%);
  
  --cyan: #06B6D4;
  --cyan-glow: rgba(6, 182, 212, 0.35);
  --mint: #10B981;
  --mint-glow: rgba(16, 185, 129, 0.3);
  --amber: #F59E0B;
  --coral: #F43F5E;
  --violet: #8B5CF6;
  --blue: #3B82F6;
  
  --text-main: #F8FAFC;
  --text-muted: #94A3B8;
  --text-dim: #64748B;
  
  --font-main: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: 'JetBrains Mono', Consolas, monospace;
  --radius-lg: 20px;
  --radius-md: 12px;
  --radius-sm: 8px;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body {
  font-family: var(--font-main);
  background: var(--bg-base);
  color: var(--text-main);
  line-height: 1.6;
  background-image: 
    radial-gradient(circle at 12% 10%, rgba(99, 102, 241, 0.12) 0%, transparent 40%),
    radial-gradient(circle at 88% 30%, rgba(6, 182, 212, 0.1) 0%, transparent 45%),
    radial-gradient(circle at 50% 85%, rgba(139, 92, 246, 0.08) 0%, transparent 50%);
  background-attachment: fixed;
  -webkit-font-smoothing: antialiased;
}

a { color: var(--cyan); text-decoration: none; transition: all 0.2s; }
a:hover { color: #67E8F9; }
button, input, select { font: inherit; }

/* Sticky Navigation Header */
.navbar {
  position: sticky; top: 0; z-index: 60;
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px clamp(20px, 4vw, 56px);
  background: rgba(10, 14, 26, 0.88);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid var(--border);
}
.brand-group { display: flex; align-items: center; gap: 14px; }
.logo-chip {
  width: 42px; height: 42px; border-radius: 12px;
  background: var(--primary-gradient);
  display: grid; place-items: center;
  font-family: var(--font-mono); font-size: 1.15rem; font-weight: 800; color: #FFF;
  box-shadow: 0 0 24px var(--primary-glow);
}
.brand-title { font-weight: 800; font-size: 1.15rem; letter-spacing: -0.02em; }
.brand-title span { color: var(--cyan); }

.nav-links { display: flex; align-items: center; gap: 6px; }
.nav-pill {
  padding: 7px 13px; border-radius: 999px; font-size: 0.82rem; font-weight: 600;
  color: var(--text-muted); transition: all 0.2s; border: 1px solid transparent;
}
.nav-pill:hover, .nav-pill.active {
  background: rgba(255, 255, 255, 0.06); color: var(--text-main);
  border-color: rgba(255, 255, 255, 0.12);
}
.nav-pill.active {
  background: rgba(99, 102, 241, 0.15); color: #A5B4FC;
  border-color: rgba(99, 102, 241, 0.35);
}

/* Hero Section */
.hero-wrapper {
  max-width: 1440px; margin: 0 auto;
  padding: 68px 24px 56px;
  display: grid; grid-template-columns: 1.2fr 0.8fr;
  align-items: center; gap: 48px;
}
.hero-eyebrow {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 6px 14px; border-radius: 999px;
  background: rgba(99, 102, 241, 0.12); border: 1px solid rgba(99, 102, 241, 0.3);
  color: #A5B4FC; font-size: 0.78rem; font-weight: 700;
  text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 20px;
}
h1 {
  font-size: clamp(2.3rem, 4.4vw, 3.8rem); font-weight: 800;
  letter-spacing: -0.04em; line-height: 1.15; margin-bottom: 20px;
}
.gradient-text {
  background: var(--primary-gradient);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-desc {
  font-size: 1.15rem; color: var(--text-muted); max-width: 640px;
  line-height: 1.7; margin-bottom: 32px;
}
.hero-actions { display: flex; flex-wrap: wrap; gap: 14px; margin-bottom: 36px; }
.btn-glow {
  padding: 13px 26px; border-radius: var(--radius-md);
  background: var(--primary-gradient); color: #FFF;
  font-size: 0.95rem; font-weight: 700; border: none; cursor: pointer;
  box-shadow: 0 4px 20px var(--primary-glow); transition: all 0.2s;
  display: inline-flex; align-items: center; gap: 8px;
}
.btn-glow:hover { transform: translateY(-2px); box-shadow: 0 6px 28px rgba(99, 102, 241, 0.55); color: #FFF; }
.btn-glass {
  padding: 13px 24px; border-radius: var(--radius-md);
  background: var(--bg-card); color: var(--text-main);
  font-size: 0.95rem; font-weight: 700; border: 1px solid var(--border);
  cursor: pointer; transition: all 0.2s; display: inline-flex; align-items: center; gap: 8px;
}
.btn-glass:hover { background: var(--bg-card-hover); border-color: rgba(255, 255, 255, 0.2); }

/* Hero Visual: Interactive Bus Topology Hub */
.hero-visual-card {
  position: relative; border-radius: 28px;
  background: rgba(15, 23, 42, 0.75); border: 1px solid var(--border);
  padding: 26px; backdrop-filter: blur(16px);
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
  display: flex; flex-direction: column; align-items: center; justify-content: center;
}
#heroBusSvg { width: 100%; max-width: 360px; height: 340px; display: block; }

/* Main Content Layout */
.content-container { max-width: 1440px; margin: 0 auto; padding: 0 24px 100px; }
.section-block { padding-top: 80px; scroll-margin-top: 80px; }
.section-tag {
  display: inline-flex; align-items: center; gap: 6px;
  font-size: 0.76rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.12em;
  color: var(--cyan); margin-bottom: 8px; font-family: var(--font-mono);
}
h2 {
  font-size: clamp(2rem, 3.4vw, 2.7rem); font-weight: 800; letter-spacing: -0.03em;
  margin-bottom: 12px;
}
.section-lead {
  font-size: 1.05rem; color: var(--text-muted); max-width: 860px;
  line-height: 1.7; margin-bottom: 30px;
}
h3 { font-size: 1.35rem; font-weight: 800; margin-bottom: 12px; }
h4 { font-size: 1.05rem; font-weight: 750; margin-bottom: 8px; color: var(--text-main); }

/* Glass Cards & Layouts */
.glass-card {
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius-lg); padding: 28px;
  backdrop-filter: blur(16px); position: relative; overflow: hidden;
  transition: border-color 0.2s ease, transform 0.2s ease; margin-bottom: 24px;
}
.glass-card:hover { border-color: rgba(255, 255, 255, 0.14); }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }

/* Interactive Simulator Containers & Controls */
.sim-box {
  background: #060914; border: 1px solid var(--border);
  border-radius: var(--radius-md); padding: 22px; margin-top: 18px;
}
.control-row {
  display: flex; flex-wrap: wrap; align-items: center; gap: 14px;
  padding-bottom: 16px; margin-bottom: 18px; border-bottom: 1px solid var(--border);
}
.ctrl-item { display: flex; align-items: center; gap: 10px; font-size: 0.88rem; }
.ctrl-label { color: var(--text-muted); font-weight: 600; font-size: 0.84rem; }

.bus-btn-group { display: flex; flex-wrap: wrap; gap: 8px; margin: 12px 0; }
.bus-btn {
  padding: 8px 16px; border-radius: 999px; font-size: 0.82rem; font-weight: 700;
  background: var(--bg-surface); border: 1px solid var(--border);
  color: var(--text-muted); cursor: pointer; transition: all 0.2s;
}
.bus-btn:hover { background: #334155; color: #FFF; }
.bus-btn.active {
  background: rgba(99, 102, 241, 0.2); border-color: var(--primary);
  color: #A5B4FC; box-shadow: 0 0 16px var(--primary-glow);
}

/* Tables */
.table-wrap {
  overflow-x: auto; border-radius: var(--radius-md);
  border: 1px solid var(--border); margin: 16px 0;
}
table.tech-tbl {
  width: 100%; border-collapse: collapse; text-align: left; font-size: 0.88rem;
}
table.tech-tbl th {
  background: #111827; color: var(--text-main); font-weight: 700;
  padding: 12px 16px; border-bottom: 1px solid var(--border); white-space: nowrap;
}
table.tech-tbl td {
  padding: 12px 16px; border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  color: var(--text-muted);
}
table.tech-tbl tr:hover td { background: rgba(255, 255, 255, 0.02); color: var(--text-main); }

/* Badges */
.badge {
  display: inline-block; padding: 3px 9px; border-radius: 6px;
  font-size: 0.72rem; font-weight: 800; font-family: var(--font-mono); text-transform: uppercase;
}
.badge-indigo { background: rgba(99, 102, 241, 0.2); color: #A5B4FC; border: 1px solid rgba(99, 102, 241, 0.4); }
.badge-cyan { background: rgba(6, 182, 212, 0.2); color: #22D3EE; border: 1px solid rgba(6, 182, 212, 0.4); }
.badge-mint { background: rgba(16, 185, 129, 0.2); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.4); }
.badge-amber { background: rgba(245, 158, 11, 0.2); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.4); }
.badge-coral { background: rgba(244, 63, 94, 0.2); color: #FB7185; border: 1px solid rgba(244, 63, 94, 0.4); }

/* Code Snippets */
pre.code-box {
  background: #080C16; border: 1px solid var(--border); border-radius: var(--radius-sm);
  padding: 16px; font-family: var(--font-mono); font-size: 0.83rem; color: #CBD5E1;
  overflow-x: auto; line-height: 1.55; margin: 12px 0;
}

/* Callout Alert */
.callout {
  padding: 16px 20px; border-radius: var(--radius-md); margin: 16px 0;
  border-left: 4px solid var(--primary); background: rgba(99, 102, 241, 0.08); font-size: 0.9rem;
}
.callout.alert-mint { border-left-color: var(--mint); background: rgba(16, 185, 129, 0.08); }
.callout.alert-coral { border-left-color: var(--coral); background: rgba(244, 63, 94, 0.08); }
.callout.alert-amber { border-left-color: var(--amber); background: rgba(245, 158, 11, 0.08); }

/* UART Packet Frame Elements */
.bit-frame-container {
  display: flex; gap: 4px; overflow-x: auto; padding: 14px 0;
}
.bit-box {
  min-width: 58px; height: 75px; border-radius: 8px;
  background: #0D1424; border: 1.5px solid #23324D;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  font-family: var(--font-mono); transition: all 0.2s; position: relative;
}
.bit-box.active {
  border-color: var(--cyan); box-shadow: 0 0 16px var(--cyan-glow);
  background: rgba(6, 182, 212, 0.15);
}
.bit-val { font-size: 1.4rem; font-weight: 800; color: #FFF; }
.bit-tag { font-size: 0.68rem; color: var(--text-muted); font-weight: 700; margin-top: 3px; }
.bit-box.is-start { border-color: var(--amber); background: rgba(245, 158, 11, 0.12); }
.bit-box.is-stop { border-color: var(--mint); background: rgba(16, 185, 129, 0.12); }

/* QUIZ STYLES (MATCHES MCU QUIZ ENGINE) */
.quiz-header {
  display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px;
  padding-bottom: 18px; border-bottom: 1px solid var(--border); margin-bottom: 22px;
}
.quiz-opt-btn {
  display: flex; align-items: flex-start; gap: 14px; text-align: left;
  padding: 16px 20px; border-radius: var(--radius-md);
  background: rgba(30, 41, 59, 0.4); border: 1.5px solid var(--border);
  color: var(--text-main); font-size: 0.94rem; cursor: pointer; transition: all 0.15s ease;
  line-height: 1.5; margin-bottom: 10px; width: 100%;
}
.quiz-opt-btn:hover { border-color: var(--cyan); background: rgba(30, 41, 59, 0.7); }
.quiz-opt-idx {
  min-width: 28px; height: 28px; border-radius: 8px;
  background: rgba(255, 255, 255, 0.06); display: grid; place-items: center;
  font-family: var(--font-mono); font-weight: 800; font-size: 0.8rem; color: var(--cyan);
}
.quiz-opt-btn.correct { background: rgba(16, 185, 129, 0.2); border-color: var(--mint); }
.quiz-opt-btn.correct .quiz-opt-idx { background: var(--mint); color: #042523; }
.quiz-opt-btn.wrong { background: rgba(244, 63, 94, 0.2); border-color: var(--coral); }
.quiz-opt-btn.wrong .quiz-opt-idx { background: var(--coral); color: #FFF; }

.feedback-alert {
  padding: 16px 20px; border-radius: var(--radius-md); margin: 18px 0;
  display: none; font-size: 0.92rem; line-height: 1.6;
}
.feedback-alert.show { display: block; animation: fadeIn 0.2s ease; }
.feedback-alert.corr { background: rgba(16, 185, 129, 0.15); border: 1px solid var(--mint); color: #D1FAE5; }
.feedback-alert.inc { background: rgba(244, 63, 94, 0.15); border: 1px solid var(--coral); color: #FFE4E6; }

@keyframes fadeIn { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: translateY(0); } }

/* Responsive adjustments */
@media (max-width: 1080px) {
  .hero-wrapper { grid-template-columns: 1fr; }
  .grid-2, .grid-3, .grid-4 { grid-template-columns: 1fr; }
  .nav-links { display: none; }
}
</style>
</head>
<body>

<!-- TOP NAV -->
<nav class="navbar">
  <div class="brand-group">
    <div class="logo-chip">BUS</div>
    <div class="brand-title">Embedded Systems <span>// PROTOCOLS &amp; HARDWARE LAB</span></div>
  </div>
  <div class="nav-links">
    <a class="nav-pill active" href="#uart">01 UART</a>
    <a class="nav-pill" href="#spi">02 SPI</a>
    <a class="nav-pill" href="#i2c">03 I²C</a>
    <a class="nav-pill" href="#can">04 CAN &amp; CAN FD</a>
    <a class="nav-pill" href="#usb-eth">05 USB &amp; Ethernet</a>
    <a class="nav-pill" href="#wireless">06 Wireless</a>
    <a class="nav-pill" href="#conditioning">07 Conditioning</a>
    <a class="nav-pill" href="#motor">08 Motor Drives</a>
    <a class="nav-pill" href="#quiz">09 Exam Quiz</a>
  </div>
  <a class="btn-glow" style="padding:8px 18px;font-size:0.84rem" href="#quiz">15-Q Quiz 📝</a>
</nav>

<!-- HERO -->
<div class="hero-wrapper">
  <div>
    <div class="hero-eyebrow">Industry-Grade Hardware Interfacing Masterclass</div>
    <h1>Communication Protocols &amp; <span class="gradient-text">Hardware Interfacing</span></h1>
    <p class="hero-desc">
      A comprehensive deep dive into embedded physical layers and power stages. Master <strong>UART 16× oversampling, SPI 4-modes, I²C open-drain wire-AND, CAN/CAN FD differential arbitration, USB 2.0 enumeration, RMII Ethernet, Op-Amp signal conditioning</strong>, and <strong>H-bridge shoot-through protection</strong>.
    </p>
    <div class="hero-actions">
      <a class="btn-glow" href="#uart">Simulate UART &amp; SPI ⚡</a>
      <a class="btn-glass" href="#can">CAN Arbitration Race 🏎️</a>
      <a class="btn-glass" href="#conditioning">Op-Amp Filter Scope 🎛️</a>
      <a class="btn-glass" href="#quiz">15-Question Technical Quiz 📝</a>
    </div>
  </div>

  <div class="hero-visual-card">
    <svg id="heroBusSvg" viewBox="0 0 360 340">
      <!-- Central MCU Node -->
      <rect x="110" y="100" width="140" height="140" rx="16" fill="#0B132B" stroke="#6366F1" stroke-width="2.5"/>
      <rect x="125" y="115" width="110" height="110" rx="10" fill="#060914" stroke="rgba(255,255,255,0.08)" stroke-width="1.5"/>
      <text x="180" y="162" fill="#FFF" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="800" text-anchor="middle">MCU CORE</text>
      <text x="180" y="180" fill="#06B6D4" font-family="'JetBrains Mono', monospace" font-size="9" text-anchor="middle">I/O Interfacing</text>

      <!-- Satellite Peripherals -->
      <!-- Top: CAN Transceiver -->
      <rect x="130" y="15" width="100" height="45" rx="8" fill="rgba(244, 63, 94, 0.15)" stroke="#F43F5E" stroke-width="1.5"/>
      <text x="180" y="42" fill="#FFF" font-family="'JetBrains Mono', monospace" font-size="9" font-weight="700" text-anchor="middle">CAN / CAN FD</text>
      <line x1="180" y1="60" x2="180" y2="100" stroke="#F43F5E" stroke-width="2" stroke-dasharray="3,3"/>

      <!-- Right: SPI & I2C Sensors -->
      <rect x="270" y="145" width="80" height="50" rx="8" fill="rgba(6, 182, 212, 0.15)" stroke="#06B6D4" stroke-width="1.5"/>
      <text x="310" y="170" fill="#FFF" font-family="'JetBrains Mono', monospace" font-size="9" font-weight="700" text-anchor="middle">SPI / I²C</text>
      <text x="310" y="184" fill="#94A3B8" font-family="'JetBrains Mono', monospace" font-size="8" text-anchor="middle">Sensors</text>
      <line x1="250" y1="170" x2="270" y2="170" stroke="#06B6D4" stroke-width="2"/>

      <!-- Bottom: Motor Drive & Power Stage -->
      <rect x="130" y="275" width="100" height="48" rx="8" fill="rgba(16, 185, 129, 0.15)" stroke="#10B981" stroke-width="1.5"/>
      <text x="180" y="298" fill="#FFF" font-family="'JetBrains Mono', monospace" font-size="9" font-weight="700" text-anchor="middle">H-Bridge Drive</text>
      <text x="180" y="312" fill="#34D399" font-family="'JetBrains Mono', monospace" font-size="8" text-anchor="middle">Motor / Actuator</text>
      <line x1="180" y1="240" x2="180" y2="275" stroke="#10B981" stroke-width="2"/>

      <!-- Left: USB / Ethernet PHY -->
      <rect x="10" y="145" width="80" height="50" rx="8" fill="rgba(139, 92, 246, 0.15)" stroke="#8B5CF6" stroke-width="1.5"/>
      <text x="50" y="170" fill="#FFF" font-family="'JetBrains Mono', monospace" font-size="9" font-weight="700" text-anchor="middle">USB / ETH</text>
      <text x="50" y="184" fill="#A5B4FC" font-family="'JetBrains Mono', monospace" font-size="8" text-anchor="middle">High Speed</text>
      <line x1="90" y1="170" x2="110" y2="170" stroke="#8B5CF6" stroke-width="2"/>
    </svg>
  </div>
</div>

<div class="content-container">

  <!-- =============================================================
       MODULE 01: UART & USART
       ============================================================= -->
  <section id="uart" class="section-block">
    <span class="section-tag">Module 01 // Asynchronous Serial</span>
    <h2>UART &amp; USART: Framing, Baud Generation &amp; 16× Oversampling</h2>
    <p class="section-lead">
      Universal Asynchronous Receiver-Transmitter (UART) requires no shared clock wire between devices. Instead, transmitter and receiver agree on a nominal baud rate, and the receiver synchronizes its internal high-frequency clock to incoming falling edges.
    </p>

    <div class="glass-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:16px;">
        <h3>Interactive UART Frame Generator &amp; 16× Receiver Engine</h3>
        <span class="badge badge-cyan">Physical Layer Simulator</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.92rem; margin-bottom:14px;">
        Type an ASCII character to generate its 10-bit physical frame: <strong>1 Start Bit (0), 8 Data Bits (LSB-first), 1 Optional Parity, and 1 Stop Bit (1)</strong>. Step through the 16× oversampling clock to see how hardware samples at the center (tick 8) using 3-sample majority voting.
      </p>

      <div class="control-row">
        <div class="ctrl-item">
          <span class="ctrl-label">Input Character:</span>
          <input type="text" id="uartChar" value="A" maxlength="1" style="width:50px; background:#1E293B; border:1px solid var(--border); color:#FFF; padding:6px; border-radius:6px; text-align:center; font-family:var(--font-mono); font-weight:800;">
        </div>
        <div class="ctrl-item">
          <span class="ctrl-label">Baud Rate:</span>
          <select id="uartBaud" style="background:#1E293B; border:1px solid var(--border); color:#FFF; padding:6px 12px; border-radius:6px;">
            <option value="9600">9600 Baud (104.16 µs/bit)</option>
            <option value="115200" selected>115200 Baud (8.68 µs/bit)</option>
            <option value="921600">921600 Baud (1.08 µs/bit)</option>
          </select>
        </div>
        <div class="ctrl-item">
          <span class="ctrl-label">Parity:</span>
          <select id="uartParity" style="background:#1E293B; border:1px solid var(--border); color:#FFF; padding:6px 12px; border-radius:6px;">
            <option value="none" selected>8N1 (No Parity)</option>
            <option value="even">8E1 (Even Parity)</option>
            <option value="odd">8O1 (Odd Parity)</option>
          </select>
        </div>
        <button class="btn-glow" style="padding:7px 16px; font-size:0.84rem;" onclick="stepUartReceiver()">▶ Step 16× Sampling Clock</button>
        <button class="btn-glass" style="padding:7px 14px; font-size:0.84rem;" onclick="resetUartReceiver()">Reset</button>
      </div>

      <div class="sim-box">
        <div style="display:flex; justify-content:space-between; font-family:var(--font-mono); font-size:0.85rem; color:var(--cyan); margin-bottom:10px;">
          <span id="uartCharMeta">Character: 'A' (ASCII 0x41 / Binary: 01000001b)</span>
          <span id="uartTimingMeta">Bit Duration: 8.68 µs</span>
        </div>

        <div class="bit-frame-container" id="uartFrameBox">
          <!-- Populated by JavaScript -->
        </div>

        <div style="margin-top:14px; padding:12px 16px; background:#0B1120; border-radius:8px; font-size:0.86rem; color:#94A3B8; font-family:var(--font-mono); border-left:3px solid var(--cyan);">
          <strong style="color:#FFF;">Receiver Status:</strong> <span id="uartStatusText">Line is idling in quiescent HIGH state. Click "Step 16× Sampling Clock" to advance through bit sampling.</span>
        </div>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 02: SPI (SERIAL PERIPHERAL INTERFACE)
       ============================================================= -->
  <section id="spi" class="section-block">
    <span class="section-tag">Module 02 // High-Speed Synchronous</span>
    <h2>SPI: 4-Wire Bus, Shift Registers &amp; CPOL / CPHA Modes</h2>
    <p class="section-lead">
      SPI delivers raw streaming speeds exceeding 50+ MHz by transmitting full-duplex synchronous data over 4 lines: <strong>MOSI, MISO, SCK, and CS (Chip Select)</strong>. It has no hardware addressing or acknowledgment protocol overhead.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>SPI 4 Operating Modes (CPOL &amp; CPHA)</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:16px;">
          Mismatched clock polarity or phase between MCU master and peripheral sensor causes bit shifts and corrupted values. Select a mode to inspect its live waveform:
        </p>

        <div class="bus-btn-group">
          <button class="bus-btn active" onclick="setSpiMode(0, this)">Mode 0 (0,0)</button>
          <button class="bus-btn" onclick="setSpiMode(1, this)">Mode 1 (0,1)</button>
          <button class="bus-btn" onclick="setSpiMode(2, this)">Mode 2 (1,0)</button>
          <button class="bus-btn" onclick="setSpiMode(3, this)">Mode 3 (1,1)</button>
        </div>

        <div class="sim-box" style="padding:14px;">
          <canvas id="spiCanvas" width="500" height="200" style="width:100%; height:200px; background:#040711; border-radius:6px; display:block;"></canvas>
          <div id="spiModeInfo" style="margin-top:12px; font-size:0.85rem; color:var(--text-main); line-height:1.6;">
            <strong>Mode 0 (CPOL=0, CPHA=0):</strong> Clock rests LOW. Data is sampled on the <span style="color:var(--cyan);font-weight:700;">1st (Rising) edge</span> and toggled on the <span style="color:var(--coral);font-weight:700;">2nd (Falling) edge</span>. Most common sensor mode.
          </div>
        </div>
      </div>

      <div class="glass-card">
        <h3>Master-Slave Shift Register Loop</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          Internally, SPI forms an 8-bit or 16-bit circular shift register. On every clock tick, the Master shifts 1 bit out on MOSI while simultaneously shifting 1 bit in from MISO:
        </p>
        <div style="background:#080C16; border:1px solid var(--border); border-radius:10px; padding:16px; margin:14px 0; font-family:var(--font-mono); font-size:0.84rem;">
          <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
            <span style="color:var(--cyan);">MASTER [Shift Reg]</span>
            <span style="color:var(--mint);">SLAVE [Shift Reg]</span>
          </div>
          <div style="color:var(--text-muted); line-height:1.7;">
            1. Master sets CS LOW (Device active).<br>
            2. For each SCK edge: MOSI bit pushed into Slave; MISO bit pushed into Master.<br>
            3. After 8 clocks, bytes are completely swapped!<br>
            4. Master pulls CS HIGH to latch transfer.
          </div>
        </div>
        <div class="callout alert-amber" style="margin:0;">
          <strong>Daisy Chaining vs Dedicated CS:</strong> In star topology, each slave requires an independent GPIO pin for CS. In daisy-chain mode, MOSI passes through Slave 1 to Slave 2, saving MCU pins but requiring sequential multi-byte streaming.
        </div>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 03: I2C (INTER-INTEGRATED CIRCUIT)
       ============================================================= -->
  <section id="i2c" class="section-block">
    <span class="section-tag">Module 03 // 2-Wire Multi-Drop Bus</span>
    <h2>I²C: Open-Drain Architecture, Wire-AND &amp; Clock Stretching</h2>
    <p class="section-lead">
      Invented by Philips, I²C connects dozens of chips using only 2 wires: <strong>SDA (Data) and SCL (Clock)</strong>. Because all output stages are open-drain, pins never actively drive HIGH, eliminating bus contention and short-circuits.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>Open-Drain &amp; Pull-Up Resistor Physics</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          An open-drain pin connects the physical wire to the Drain of an internal NMOS transistor. The transistor can pull the wire to GND (Logic 0) or turn OFF, letting the external pull-up resistor ($R_P$) pull the wire up to $V_{DD}$ (Logic 1).
        </p>

        <div class="table-wrap">
          <table class="tech-tbl">
            <thead>
              <tr>
                <th>I²C Speed Mode</th>
                <th>Clock Rate</th>
                <th>Max Bus Capacitance ($C_b$)</th>
                <th>Typical $R_P$ Value</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Standard Mode (Sm)</strong></td>
                <td>100 kHz</td>
                <td>400 pF</td>
                <td>4.7 kΩ</td>
              </tr>
              <tr>
                <td><strong>Fast Mode (Fm)</strong></td>
                <td>400 kHz</td>
                <td>400 pF</td>
                <td>2.2 kΩ</td>
              </tr>
              <tr>
                <td><strong>Fast Mode Plus (Fm+)</strong></td>
                <td>1.0 MHz</td>
                <td>550 pF</td>
                <td>1.0 kΩ</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="callout alert-coral" style="margin-top:12px;">
          <strong>Why $R_P$ Value Matters:</strong> If $R_P$ is too small, excessive current ($>3\text{ mA}$) flows into the low-side NMOS, violating $V_{OL(max)} = 0.4\text{ V}$. If $R_P$ is too large, the $RC$ time constant rounds off clock edges, causing communication timeouts!
        </div>
      </div>

      <div class="glass-card">
        <h3>The 5 Core I²C Protocol Phases</h3>
        <ul style="padding-left:18px; color:var(--text-muted); font-size:0.88rem; line-height:1.7;">
          <li style="margin-bottom:8px;"><strong style="color:var(--text-main);">1. START Condition (S):</strong> SDA transitions from HIGH to LOW while SCL remains HIGH. Only Masters can issue a START.</li>
          <li style="margin-bottom:8px;"><strong style="color:var(--text-main);">2. 7-bit Slave Address + R/W:</strong> Master transmits 7 address bits followed by bit 8 (0 = Write, 1 = Read).</li>
          <li style="margin-bottom:8px;"><strong style="color:var(--text-main);">3. 9th-Clock ACK / NACK:</strong> Master releases SDA. The targeted Slave pulls SDA LOW to acknowledge (<span style="color:var(--mint);font-weight:700;">ACK = 0</span>). Leaving SDA HIGH indicates <span style="color:var(--coral);font-weight:700;">NACK = 1</span>.</li>
          <li style="margin-bottom:8px;"><strong style="color:var(--text-main);">4. Data Byte Transfers:</strong> 8-bit MSB-first bytes followed by receiver ACK.</li>
          <li style="margin-bottom:8px;"><strong style="color:var(--text-main);">5. Clock Stretching:</strong> When a slow peripheral is busy (e.g. running an internal ADC conversion), it holds SCL LOW to pause the Master!</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 04: CAN & CAN FD
       ============================================================= -->
  <section id="can" class="section-block">
    <span class="section-tag">Module 04 // Automotive &amp; Industrial Backbone</span>
    <h2>CAN 2.0B &amp; CAN FD: Differential Signaling &amp; Arbitration</h2>
    <p class="section-lead">
      Controller Area Network (ISO 11898) is the global standard for harsh automotive and industrial environments. It provides hardware-level message priority arbitration and electromagnetic noise immunity via a 2-wire differential pair.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>Differential Bus Levels &amp; 120 Ω Termination</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          CAN transceivers communicate across <strong>CAN_H and CAN_L</strong>. Electromagnetic interference (EMI) induces equal noise voltages on both twisted wires; subtracting them at the receiver ($V_{diff} = V_{CANH} - V_{CANL}$) cancels common-mode noise completely.
        </p>

        <div class="table-wrap">
          <table class="tech-tbl">
            <thead>
              <tr>
                <th>Bus State</th>
                <th>Logic</th>
                <th>CAN_H</th>
                <th>CAN_L</th>
                <th>$V_{diff}$</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong style="color:var(--mint);">Recessive</strong></td>
                <td>Bit 1</td>
                <td>2.5 V</td>
                <td>2.5 V</td>
                <td>0.0 V (Nominal)</td>
              </tr>
              <tr>
                <td><strong style="color:var(--coral);">Dominant</strong></td>
                <td>Bit 0</td>
                <td>3.5 V</td>
                <td>1.5 V</td>
                <td>+2.0 V (Driven)</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="callout alert-coral" style="margin-top:12px;">
          <strong>120 Ω Split Termination:</strong> Both cable ends require a $120\,\Omega$ resistor ($60\,\Omega$ equivalent parallel load) matching the characteristic impedance of the twisted-pair cable. Missing termination causes electrical reflections that corrupt frames!
        </div>
      </div>

      <div class="glass-card">
        <h3>CAN 2.0B vs CAN FD (Flexible Data-Rate)</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          Classic CAN 2.0B is limited to 1 Mbps and 8 payload bytes because the arbitration phase requires signal propagation across the entire physical cable length. CAN FD solves this by splitting the frame:
        </p>

        <div class="table-wrap">
          <table class="tech-tbl">
            <thead>
              <tr>
                <th>Parameter</th>
                <th>Classic CAN 2.0B</th>
                <th>CAN FD (ISO 11898-1)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Max Payload</td>
                <td>8 Bytes</td>
                <td><strong style="color:var(--mint);">Up to 64 Bytes</strong> (8× boost)</td>
              </tr>
              <tr>
                <td>Arbitration Speed</td>
                <td>Up to 1 Mbps</td>
                <td>Up to 1 Mbps (Safe across long bus)</td>
              </tr>
              <tr>
                <td>Data Phase Speed</td>
                <td>Locked at 1 Mbps</td>
                <td><strong style="color:var(--cyan);">2 to 8 Mbps</strong> (Switched via BRS bit)</td>
              </tr>
              <tr>
                <td>CRC Protection</td>
                <td>15-bit CRC</td>
                <td>17-bit / 21-bit CRC</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Live Interactive CAN Arbitration Simulator -->
    <div class="glass-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:14px;">
        <h3>Interactive Non-Destructive Bit-wise Arbitration Simulator</h3>
        <span class="badge badge-indigo">CSMA/NBA Simulator</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.92rem; margin-bottom:14px;">
        In CAN, <strong>Dominant (0) physically overwrites Recessive (1)</strong>. Every node listens while transmitting. If a node transmits a Recessive (1) but detects a Dominant (0) on the physical bus, it has lost arbitration to a higher-priority message and yields immediately without corrupting the winning frame!
      </p>

      <div class="control-row">
        <div class="ctrl-item">
          <span class="ctrl-label">Node A (Brake ECU ID):</span>
          <input type="text" id="canIdA" value="0x120" style="width:75px; background:#1E293B; border:1px solid var(--border); color:#FFF; padding:6px; border-radius:6px; font-family:var(--font-mono); font-weight:800;">
        </div>
        <div class="ctrl-item">
          <span class="ctrl-label">Node B (HVAC ECU ID):</span>
          <input type="text" id="canIdB" value="0x124" style="width:75px; background:#1E293B; border:1px solid var(--border); color:#FFF; padding:6px; border-radius:6px; font-family:var(--font-mono); font-weight:800;">
        </div>
        <button class="btn-glow" style="padding:7px 16px; font-size:0.84rem;" onclick="runCanArbitration()">⚔️ Run Arbitration Race</button>
        <button class="btn-glass" style="padding:7px 14px; font-size:0.84rem;" onclick="resetCanSim()">Reset</button>
      </div>

      <div class="sim-box" id="canResultBox" style="font-family:var(--font-mono); font-size:0.86rem; line-height:1.7;">
        Click <strong>"Run Arbitration Race"</strong> to compare the 11-bit Identifier fields bit-by-bit and observe the exact clock tick where Node B yields control!
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 05: USB & ETHERNET
       ============================================================= -->
  <section id="usb-eth" class="section-block">
    <span class="section-tag">Module 05 // High-Bandwidth &amp; Networking</span>
    <h2>USB 2.0 &amp; Embedded Ethernet: Architecture &amp; PHYs</h2>
    <p class="section-lead">
      When embedded devices transfer megabytes of telemetry, stream sensor data, or join industrial networks, microcontrollers interface to USB 2.0 transceivers or Ethernet MAC/PHY controllers.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>USB 2.0 Host-Centric Architecture</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          USB devices never initiate transfers on their own; all transactions are scheduled and polled by the USB Host.
        </p>

        <div style="background:#080C16; border:1px solid var(--border); border-radius:10px; padding:16px; margin-bottom:14px; font-size:0.85rem;">
          <div style="font-weight:700; color:var(--cyan); margin-bottom:6px;">The 4 USB Transfer Types:</div>
          <ul style="padding-left:18px; color:var(--text-muted); line-height:1.65;">
            <li><strong>Control:</strong> Used for enumeration and configuration on Endpoint 0. Guaranteed delivery.</li>
            <li><strong>Interrupt:</strong> Guaranteed-latency periodic polling for human-interface devices (HID keyboards, mice, sensors).</li>
            <li><strong>Bulk:</strong> High-bandwidth bursts with hardware retry and error detection (USB flash drives, logging).</li>
            <li><strong>Isochronous:</strong> Real-time streaming (audio, video). Guaranteed bandwidth, but <em>no retransmission</em> upon error!</li>
          </ul>
        </div>

        <div class="callout alert-mint" style="margin:0;">
          <strong>Attachment Detection:</strong> Full-Speed (12 Mbps) devices pull the <strong>D+</strong> line HIGH with a $1.5\text{ k}\Omega$ resistor to 3.3V. Low-Speed (1.5 Mbps) devices pull up the <strong>D-</strong> line instead!
        </div>
      </div>

      <div class="glass-card">
        <h3>Embedded Ethernet (RMII &amp; MAC/PHY)</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          Modern 32-bit MCUs integrate an on-chip <strong>Ethernet MAC</strong>, which connects to an external transceiver chip (<strong>PHY</strong>, e.g. LAN8720) via RMII.
        </p>

        <div class="table-wrap">
          <table class="tech-tbl">
            <thead>
              <tr>
                <th>Standard</th>
                <th>Data Bus</th>
                <th>Clock Speed</th>
                <th>MCU Pin Count</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>MII (Media Independent)</strong></td>
                <td>4-bit TX, 4-bit RX</td>
                <td>25 MHz</td>
                <td>16 Pins (High overhead)</td>
              </tr>
              <tr>
                <td><strong>RMII (Reduced MII)</strong></td>
                <td>2-bit TX, 2-bit RX</td>
                <td>50 MHz</td>
                <td><strong style="color:var(--mint);">7-9 Pins</strong> (Industry standard)</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="callout alert-indigo" style="margin-top:12px;">
          <strong>Galvanic Isolation:</strong> Ethernet cables run across buildings. Every RJ-45 jack incorporates <strong>1.5 kV pulse magnetics</strong> (transformers) to protect MCU silicon from ground loops and ESD spikes!
        </div>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 06: WIRELESS PROTOCOLS
       ============================================================= -->
  <section id="wireless" class="section-block">
    <span class="section-tag">Module 06 // IoT &amp; Telemetry Stacks</span>
    <h2>Wireless Stacks: BLE, Wi-Fi, Zigbee/Thread &amp; LoRaWAN</h2>
    <p class="section-lead">
      Selecting a wireless protocol is a direct engineering trade-off between **range, power budget (battery life)**, and **data bandwidth**.
    </p>

    <div class="glass-card">
      <div class="table-wrap">
        <table class="tech-tbl">
          <thead>
            <tr>
              <th>Protocol</th>
              <th>Frequency Band</th>
              <th>Range</th>
              <th>Throughput</th>
              <th>Power Profile</th>
              <th>Topology</th>
              <th>Ideal Application</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong style="color:var(--cyan);">BLE (Bluetooth 5.x)</strong></td>
              <td>2.4 GHz ISM</td>
              <td>10 – 100 m</td>
              <td>1 – 2 Mbps</td>
              <td><span class="badge badge-mint">Coin Cell (Years)</span></td>
              <td>Star / BLE Mesh</td>
              <td>Wearables, medical monitors, smartphone sensors</td>
            </tr>
            <tr>
              <td><strong style="color:var(--amber);">Wi-Fi (802.11 b/g/n/ax)</strong></td>
              <td>2.4 &amp; 5 GHz</td>
              <td>30 – 100 m</td>
              <td>54 – 300+ Mbps</td>
              <td><span class="badge badge-coral">High (100–300 mA)</span></td>
              <td>Star (Access Point)</td>
              <td>Video streaming, OTA firmware downloads, gateways</td>
            </tr>
            <tr>
              <td><strong style="color:var(--violet);">Zigbee / Thread</strong></td>
              <td>2.4 GHz (802.15.4)</td>
              <td>10 – 75 m</td>
              <td>250 kbps</td>
              <td><span class="badge badge-mint">Low (Sleep duty cycles)</span></td>
              <td><strong style="color:var(--violet);">Self-Healing Mesh</strong></td>
              <td>Smart lighting, building automation, Matter devices</td>
            </tr>
            <tr>
              <td><strong style="color:var(--mint);">LoRa / LoRaWAN</strong></td>
              <td>Sub-GHz (868/915 MHz)</td>
              <td><strong style="color:var(--mint);">2 – 15 km</strong></td>
              <td>0.3 – 50 kbps</td>
              <td><span class="badge badge-mint">Ultra-Low (10-yr Battery)</span></td>
              <td>Star-of-Stars Gateways</td>
              <td>Smart agriculture, city utility meters, asset tracking</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 07: SENSORS & SIGNAL CONDITIONING
       ============================================================= -->
  <section id="conditioning" class="section-block">
    <span class="section-tag">Module 07 // Analog Front-End &amp; Conditioning</span>
    <h2>Sensors, Op-Amps &amp; Active Low-Pass Anti-Aliasing Filters</h2>
    <p class="section-lead">
      Real-world physical signals (microvolts from strain gauges, millivolts from thermocouples) require amplification, impedance buffering, and low-pass filtering before entering the microcontroller ADC.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>Operational Amplifier Topologies</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          Op-amps provide ultra-high input impedance ($Z_{in} \approx \infty$) so the sensor signal is never loaded:
        </p>
        <div style="background:#080C16; border:1px solid var(--border); border-radius:8px; padding:14px; margin-bottom:10px;">
          <strong style="color:var(--mint);">1. Non-Inverting Amplifier:</strong>
          <div style="font-family:var(--font-mono); color:#FFF; margin:4px 0;">$V_{out} = V_{in} \times \left(1 + \frac{R_f}{R_1}\right)$</div>
          <span style="font-size:0.8rem; color:var(--text-muted);">Maintains signal polarity. Ideal for high-impedance sensors.</span>
        </div>
        <div style="background:#080C16; border:1px solid var(--border); border-radius:8px; padding:14px;">
          <strong style="color:var(--cyan);">2. Inverting Amplifier:</strong>
          <div style="font-family:var(--font-mono); color:#FFF; margin:4px 0;">$V_{out} = -V_{in} \times \left(\frac{R_f}{R_{in}}\right)$</div>
          <span style="font-size:0.8rem; color:var(--text-muted);">Inverts polarity. Input impedance is set directly by $R_{in}$.</span>
        </div>
      </div>

      <div class="glass-card">
        <h3>Bidirectional 3.3V ↔ 5V MOSFET Level Shifter</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          Connecting 5V sensors directly to 3.3V MCUs destroys internal clamping diodes. A single N-channel MOSFET with Gate tied to 3.3V solves this:
        </p>
        <ul style="padding-left:18px; color:var(--text-muted); font-size:0.85rem; line-height:1.65;">
          <li><strong>Idle State:</strong> Gate is 3.3V, Source is 3.3V ($V_{GS} = 0\text{V}$). MOSFET is OFF. Both sides float at 3.3V and 5V via pull-ups.</li>
          <li><strong>3.3V MCU pulls LOW (0V):</strong> Source drops to 0V ($V_{GS} = 3.3\text{V} > V_{th}$). MOSFET turns ON, pulling 5V side down to 0V!</li>
          <li><strong>5V Device pulls LOW (0V):</strong> Body diode conducts, pulling Source to ~0.7V. This triggers $V_{GS} > V_{th}$, clamping the 3.3V side to 0V.</li>
        </ul>
      </div>
    </div>

    <!-- Active Filter Simulator -->
    <div class="glass-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:14px;">
        <h3>Live Active Low-Pass Anti-Aliasing Filter Simulator</h3>
        <span class="badge badge-mint">Interactive Scope</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.92rem; margin-bottom:14px;">
        Nyquist criteria dictates that all input frequencies above half the sampling rate ($f > f_s / 2$) must be attenuated; otherwise, high-frequency EMI aliases into measurements as false readings! Adjust the filter cutoff ($f_c = \frac{1}{2\pi RC}$) below:
      </p>

      <div class="control-row">
        <div class="ctrl-item">
          <span class="ctrl-label">Resistor R:</span>
          <input type="range" id="fltRes" min="1" max="100" value="10" oninput="recalcFilter()">
          <span id="fltResVal" style="font-family:var(--font-mono); font-weight:800; color:var(--cyan);">10 kΩ</span>
        </div>
        <div class="ctrl-item">
          <span class="ctrl-label">Capacitor C:</span>
          <input type="range" id="fltCap" min="1" max="100" value="15" oninput="recalcFilter()">
          <span id="fltCapVal" style="font-family:var(--font-mono); font-weight:800; color:var(--cyan);">15 nF</span>
        </div>
        <div class="ctrl-item">
          <span class="ctrl-label">Cutoff Frequency ($f_c$):</span>
          <span id="fltFcDisplay" style="font-family:var(--font-mono); font-size:1.1rem; font-weight:800; color:var(--mint);">1.06 kHz</span>
        </div>
      </div>

      <div class="sim-box" style="padding:14px;">
        <canvas id="filterCanvas" width="900" height="180" style="width:100%; height:180px; background:#040711; border-radius:6px; display:block;"></canvas>
        <div style="display:flex; justify-content:space-between; margin-top:10px; font-size:0.82rem; font-family:var(--font-mono); color:var(--text-muted);">
          <span><span style="color:#F43F5E;font-weight:700;">● Red:</span> Unfiltered Sensor Signal + 400Hz EMI Noise</span>
          <span><span style="color:#10B981;font-weight:700;">● Green:</span> Filtered Clean ADC Input Signal</span>
        </div>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 08: ACTUATORS & MOTOR CONTROL
       ============================================================= -->
  <section id="motor" class="section-block">
    <span class="section-tag">Module 08 // Power Electronics &amp; Motion</span>
    <h2>Actuators, Flyback Diodes &amp; H-Bridge Motor Control</h2>
    <p class="section-lead">
      Switching inductive loads (relays, solenoids, DC motors) generates destructive back-EMF spikes. Power stages require freewheeling clamp diodes and hardware dead-time to avoid shoot-through failure.
    </p>

    <div class="grid-2">
      <div class="glass-card">
        <h3>Inductive Kickback &amp; Flyback Clamping</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          An inductor stores energy in its magnetic field ($E = \frac{1}{2} L I^2$). When the driving MOSFET turns OFF abruptly, the collapsing field generates a massive reverse voltage spike:
        </p>
        <div style="text-align:center; font-family:var(--font-mono); font-size:1.3rem; color:var(--coral); font-weight:800; margin:14px 0;">
          $V_{spike} = -L \frac{di}{dt}$
        </div>
        <p style="color:var(--text-muted); font-size:0.88rem; line-height:1.65;">
          A $100\text{ mA}$ relay coil turning off in $100\text{ ns}$ can produce a spike exceeding <strong>$-400\text{ Volts}$</strong>, vaporizing the transistor!
        </p>
        <div class="callout alert-mint" style="margin-top:14px;">
          <strong>Flyback Diode Solution:</strong> Placing a fast diode (e.g. 1N4148 or Schottky) in reverse bias across the coil clamps the spike to $V_{CC} + 0.7\text{ V}$, safely recirculating the current until dissipated as heat.
        </div>
      </div>

      <div class="glass-card">
        <h3>H-Bridge Shoot-Through &amp; Dead-Time</h3>
        <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:14px;">
          An H-Bridge uses 4 MOSFET switches (Q1, Q2 High-Side; Q3, Q4 Low-Side) to reverse DC motor polarity:
        </p>
        <div class="callout alert-coral" style="margin:12px 0;">
          <strong>Shoot-Through Catastrophe:</strong> If High-Side Q1 and Low-Side Q3 in the same leg turn ON simultaneously, $V_{BUS}$ is shorted directly to GND!
        </div>
        <p style="color:var(--text-muted); font-size:0.88rem; line-height:1.65;">
          Because MOSFETs take tens of nanoseconds to discharge their gate capacitance ($t_{off}$), microcontroller PWM timers insert a programmable <strong>Dead-Time</strong> delay between turning OFF the high-side switch and turning ON the complementary low-side switch!
        </p>
      </div>
    </div>

    <!-- Interactive H-Bridge Simulator -->
    <div class="glass-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:14px;">
        <h3>Interactive H-Bridge Power Stage Simulator</h3>
        <span class="badge badge-indigo">MOSFET Switching Simulator</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.92rem; margin-bottom:14px;">
        Toggle motor drive states to observe current paths, active MOSFET gates, and dynamic braking:
      </p>

      <div class="bus-btn-group">
        <button class="bus-btn active" onclick="driveHBridge('forward', this)">Forward (Q1 + Q4 ON)</button>
        <button class="bus-btn" onclick="driveHBridge('reverse', this)">Reverse (Q2 + Q3 ON)</button>
        <button class="bus-btn" onclick="driveHBridge('brake', this)">Dynamic Brake (Q3 + Q4 ON)</button>
        <button class="bus-btn" onclick="driveHBridge('coast', this)">Coast / Idle (All OFF)</button>
      </div>

      <div class="sim-box">
        <div style="display:grid; grid-template-columns: 1fr 1fr; gap:20px; align-items:center;">
          <div style="background:#040711; border:1px solid var(--border); border-radius:10px; padding:16px; font-family:var(--font-mono); font-size:0.86rem;">
            <div style="display:flex; justify-content:space-between; margin-bottom:10px; border-bottom:1px solid var(--border); padding-bottom:6px;">
              <span style="color:var(--cyan); font-weight:700;">+V_BUS (24V Power)</span>
              <span style="color:var(--text-muted);">GND (0V)</span>
            </div>
            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px; text-align:center;">
              <div id="hbQ1" style="padding:8px; border:1px solid #334155; border-radius:6px; background:#0F172A; color:#10B981;">Q1 (High-L): ON</div>
              <div id="hbQ2" style="padding:8px; border:1px solid #334155; border-radius:6px; background:#0F172A; color:#64748B;">Q2 (High-R): OFF</div>
              <div id="hbMotorDisplay" style="grid-column: span 2; padding:14px; background:rgba(16,185,129,0.12); border:1px dashed var(--mint); border-radius:8px; font-weight:800; font-size:1.05rem; color:#FFF;">
                ⚡ MOTOR: FORWARD (CLOCKWISE)
              </div>
              <div id="hbQ3" style="padding:8px; border:1px solid #334155; border-radius:6px; background:#0F172A; color:#64748B;">Q3 (Low-L): OFF</div>
              <div id="hbQ4" style="padding:8px; border:1px solid #334155; border-radius:6px; background:#0F172A; color:#10B981;">Q4 (Low-R): ON</div>
            </div>
          </div>

          <div style="font-size:0.88rem; color:var(--text-muted); line-height:1.7;">
            <h4 style="color:var(--text-main); margin-bottom:6px;" id="hbExplainTitle">State: Forward Drive</h4>
            <p id="hbExplainText">
              Current flows from +V_BUS through High-Side MOSFET Q1, across the motor windings from Left to Right, and through Low-Side MOSFET Q4 to GND. The motor accelerates with full forward torque.
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- =============================================================
       MODULE 09: 15-QUESTION CERTIFICATION QUIZ
       ============================================================= -->
  <section id="quiz" class="section-block">
    <span class="section-tag">Module 09 // Examination</span>
    <h2>15-Question Hardware &amp; Protocols Certification Quiz</h2>
    <p class="section-lead">
      Test your technical competence across UART, SPI, I²C, CAN, CAN FD, USB, Ethernet, wireless protocols, op-amps, flyback clamping, and motor power drives.
    </p>

    <div class="glass-card">
      <div class="quiz-header">
        <div class="bus-btn-group" style="margin:0;">
          <button class="bus-btn active" onclick="filterQuiz('all', this)">All Topics (15)</button>
          <button class="bus-btn" onclick="filterQuiz('serial', this)">Serial (UART/SPI/I²C)</button>
          <button class="bus-btn" onclick="filterQuiz('can_net', this)">CAN &amp; Networks</button>
          <button class="bus-btn" onclick="filterQuiz('hardware', this)">Conditioning &amp; Motors</button>
        </div>
        <div style="font-family:var(--font-mono); font-size:0.9rem; font-weight:700; color:var(--cyan);" id="scoreTracker">
          Score: 0 / 0
        </div>
      </div>

      <!-- Quiz Player Card -->
      <div id="quizPlayerCard">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
          <span class="badge badge-indigo" id="qBadge">UART 16x Sampling</span>
          <span style="font-family:var(--font-mono); font-size:0.84rem; color:var(--text-muted);" id="qProgress">Question 1 of 15</span>
        </div>

        <h3 id="qTitleText" style="font-size:1.15rem; line-height:1.5; margin-bottom:18px; color:#FFF;">
          Question text loading...
        </h3>

        <div id="qOptionsContainer">
          <!-- Populated by JavaScript -->
        </div>

        <div class="feedback-alert" id="qFeedbackAlert">
          <!-- Populated upon answer -->
        </div>

        <div style="display:flex; justify-content:flex-end; margin-top:20px;">
          <button class="btn-glow" id="qNextButton" onclick="advanceQuizQuestion()" disabled>
            Next Question →
          </button>
        </div>
      </div>

      <!-- Final Results Card (Initially Hidden) -->
      <div id="quizResultsCard" style="display:none; text-align:center; padding:30px 10px;">
        <div style="width:120px; height:120px; margin:0 auto 20px; position:relative;">
          <svg viewBox="0 0 100 100" style="width:100%; height:100%; transform:rotate(-90deg);">
            <circle cx="50" cy="50" r="42" fill="none" stroke="#1E293B" stroke-width="8"/>
            <circle id="finalScoreCircle" cx="50" cy="50" r="42" fill="none" stroke="var(--cyan)" stroke-width="8" stroke-dasharray="264" stroke-dashoffset="264" style="transition: stroke-dashoffset 1s ease;"/>
          </svg>
          <div id="finalScorePct" style="position:absolute; inset:0; display:grid; place-items:center; font-family:var(--font-mono); font-size:1.4rem; font-weight:800; color:#FFF;">
            0%
          </div>
        </div>

        <h3 id="finalGradeHeading" style="font-size:1.5rem; margin-bottom:10px;">Performance Summary</h3>
        <p id="finalFeedbackText" style="color:var(--text-muted); max-width:600px; margin:0 auto 24px; font-size:0.95rem; line-height:1.6;">
          Your score summary will appear here.
        </p>

        <button class="btn-glow" onclick="restartQuizEngine()">Retake Quiz 🔄</button>
      </div>
    </div>
  </section>

</div>

<script>
/* =============================================================
   1. UART FRAME GENERATOR & 16X OVERSAMPLING
   ============================================================= */
let uartStepIdx = 0;

function generateUartFrame() {
  const char = document.getElementById('uartChar').value || 'A';
  const code = char.charCodeAt(0);
  const baud = parseInt(document.getElementById('uartBaud').value);
  const parity = document.getElementById('uartParity').value;

  const bitDurationUs = (1000000 / baud).toFixed(2);
  document.getElementById('uartCharMeta').textContent = `Character: '${char}' (ASCII 0x${code.toString(16).toUpperCase()} / Binary: ${code.toString(2).padStart(8, '0')}b)`;
  document.getElementById('uartTimingMeta').textContent = `Bit Duration: ${bitDurationUs} µs`;

  const box = document.getElementById('uartFrameBox');
  box.innerHTML = '';

  // Idle bit
  box.appendChild(makeBitCell('1', 'IDLE', ''));

  // Start bit
  box.appendChild(makeBitCell('0', 'START', 'is-start'));

  // 8 Data Bits (LSB-first)
  let countOnes = 0;
  for (let i = 0; i < 8; i++) {
    const bit = (code >> i) & 1;
    if (bit === 1) countOnes++;
    box.appendChild(makeBitCell(bit.toString(), `D${i}`, ''));
  }

  // Parity
  if (parity === 'even') {
    const pBit = (countOnes % 2 === 0) ? '0' : '1';
    box.appendChild(makeBitCell(pBit, 'PARITY', ''));
  } else if (parity === 'odd') {
    const pBit = (countOnes % 2 === 0) ? '1' : '0';
    box.appendChild(makeBitCell(pBit, 'PARITY', ''));
  }

  // Stop bit
  box.appendChild(makeBitCell('1', 'STOP', 'is-stop'));
}

function makeBitCell(val, tag, cls) {
  const div = document.createElement('div');
  div.className = `bit-box ${cls}`;
  div.innerHTML = `<span class="bit-val">${val}</span><span class="bit-tag">${tag}</span>`;
  return div;
}

function stepUartReceiver() {
  const cells = document.querySelectorAll('#uartFrameBox .bit-box');
  if (cells.length === 0) return;

  cells.forEach(c => c.classList.remove('active'));
  uartStepIdx = (uartStepIdx + 1) % cells.length;
  cells[uartStepIdx].classList.add('active');

  const tag = cells[uartStepIdx].querySelector('.bit-tag').textContent;
  const val = cells[uartStepIdx].querySelector('.bit-val').textContent;
  const statusEl = document.getElementById('uartStatusText');

  if (tag === 'START') {
    statusEl.innerHTML = `<strong style="color:var(--amber);">Falling Edge Detected!</strong> 16× counter synchronizes to center tick 8. Start bit validated as 0.`;
  } else if (tag === 'STOP') {
    statusEl.innerHTML = `<strong style="color:var(--mint);">Stop Bit Validated!</strong> Line sampled HIGH. Frame completed without Framing Error (FE=0). Byte pushed to RX buffer / DMA.`;
  } else if (tag === 'IDLE') {
    statusEl.textContent = 'Bus resting in quiescent HIGH state. Waiting for next start bit falling edge.';
  } else {
    statusEl.innerHTML = `Sampling <strong>${tag}</strong> at tick 8: Bit Value = <strong style="color:var(--cyan);">${val}</strong> (3-sample majority vote confirmed).`;
  }
}

function resetUartReceiver() {
  uartStepIdx = 0;
  generateUartFrame();
  document.getElementById('uartStatusText').textContent = 'Line is idling in quiescent HIGH state. Click "Step 16× Sampling Clock" to advance through bit sampling.';
}

document.getElementById('uartChar').addEventListener('input', generateUartFrame);
document.getElementById('uartBaud').addEventListener('change', generateUartFrame);
document.getElementById('uartParity').addEventListener('change', generateUartFrame);

/* =============================================================
   2. SPI 4-MODE CANVAS WAVEFORM
   ============================================================= */
let currentSpiMode = 0;

function setSpiMode(mode, btn) {
  currentSpiMode = mode;
  document.querySelectorAll('#spi .bus-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  drawSpiWaveform();
}

function drawSpiWaveform() {
  const canvas = document.getElementById('spiCanvas');
  const ctx = canvas.getContext('2d');
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  const cpol = (currentSpiMode === 2 || currentSpiMode === 3) ? 1 : 0;
  const cpha = (currentSpiMode === 1 || currentSpiMode === 3) ? 1 : 0;

  // Grid
  ctx.strokeStyle = '#1E293B';
  ctx.lineWidth = 1;
  for (let x = 60; x < w; x += 50) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
  }

  // Labels
  ctx.fillStyle = '#94A3B8';
  ctx.font = '12px "JetBrains Mono", monospace';
  ctx.fillText('CS_N', 10, 32);
  ctx.fillText('SCK', 14, 85);
  ctx.fillText('MOSI', 10, 140);
  ctx.fillText('SAMPLE', 5, 185);

  // CS Line (Active LOW)
  ctx.strokeStyle = '#F43F5E';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(60, 20); ctx.lineTo(80, 20); ctx.lineTo(80, 42);
  ctx.lineTo(450, 42); ctx.lineTo(450, 20); ctx.lineTo(490, 20);
  ctx.stroke();

  // SCK Clock
  ctx.strokeStyle = '#06B6D4';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  const baseClkY = (cpol === 0) ? 95 : 70;
  const activeClkY = (cpol === 0) ? 70 : 95;
  ctx.moveTo(60, baseClkY); ctx.lineTo(100, baseClkY);

  let edgeList = [];
  let curX = 100;
  for (let i = 0; i < 6; i++) {
    ctx.lineTo(curX, activeClkY);
    edgeList.push({ x: curX, type: (cpol === 0) ? 'rise' : 'fall' });
    curX += 25;
    ctx.lineTo(curX, activeClkY);
    ctx.lineTo(curX, baseClkY);
    edgeList.push({ x: curX, type: (cpol === 0) ? 'fall' : 'rise' });
    curX += 25;
    ctx.lineTo(curX, baseClkY);
  }
  ctx.lineTo(490, baseClkY);
  ctx.stroke();

  // MOSI Data Line
  ctx.strokeStyle = '#10B981';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(60, 140); ctx.lineTo(90, 140);
  const sampleBits = [1, 0, 1, 1, 0, 1];
  for (let i = 0; i < sampleBits.length; i++) {
    const bitY = (sampleBits[i] === 1) ? 125 : 155;
    const startX = 90 + (i * 50);
    ctx.lineTo(startX, bitY);
    ctx.lineTo(startX + 50, bitY);
  }
  ctx.lineTo(490, 140);
  ctx.stroke();

  // Highlight Sampling Points
  ctx.fillStyle = '#F59E0B';
  for (let i = 0; i < 6; i++) {
    const targetIdx = (cpha === 0) ? (i * 2) : (i * 2 + 1);
    if (targetIdx < edgeList.length) {
      const px = edgeList[targetIdx].x;
      ctx.beginPath();
      ctx.arc(px, 180, 5, 0, Math.PI * 2);
      ctx.fill();

      // Guide line
      ctx.strokeStyle = 'rgba(245, 158, 11, 0.4)';
      ctx.setLineDash([3, 3]);
      ctx.beginPath(); ctx.moveTo(px, 42); ctx.lineTo(px, 180); ctx.stroke();
      ctx.setLineDash([]);
    }
  }

  // Explanatory Text
  const infoEl = document.getElementById('spiModeInfo');
  if (currentSpiMode === 0) {
    infoEl.innerHTML = `<strong>Mode 0 (CPOL=0, CPHA=0):</strong> Clock rests LOW. Data is sampled on the <span style="color:var(--cyan);font-weight:700;">1st (Rising) edge</span> and toggled on the <span style="color:var(--coral);font-weight:700;">2nd (Falling) edge</span>. Most common default across flash chips and sensors.`;
  } else if (currentSpiMode === 1) {
    infoEl.innerHTML = `<strong>Mode 1 (CPOL=0, CPHA=1):</strong> Clock rests LOW. Data setup occurs on the <span style="color:var(--cyan);font-weight:700;">1st (Rising) edge</span> and is sampled on the <span style="color:var(--coral);font-weight:700;">2nd (Falling) edge</span>.`;
  } else if (currentSpiMode === 2) {
    infoEl.innerHTML = `<strong>Mode 2 (CPOL=1, CPHA=0):</strong> Clock rests HIGH. Data is sampled on the <span style="color:var(--coral);font-weight:700;">1st (Falling) edge</span> and toggled on the <span style="color:var(--cyan);font-weight:700;">2nd (Rising) edge</span>.`;
  } else {
    infoEl.innerHTML = `<strong>Mode 3 (CPOL=1, CPHA=1):</strong> Clock rests HIGH. Data setup occurs on the <span style="color:var(--coral);font-weight:700;">1st (Falling) edge</span> and is sampled on the <span style="color:var(--cyan);font-weight:700;">2nd (Rising) edge</span>.`;
  }
}

/* =============================================================
   3. CAN ARBITRATION SIMULATOR
   ============================================================= */
function runCanArbitration() {
  const idAVal = parseInt(document.getElementById('canIdA').value.trim(), 16);
  const idBVal = parseInt(document.getElementById('canIdB').value.trim(), 16);

  if (isNaN(idAVal) || isNaN(idBVal)) {
    alert("Please provide valid hexadecimal IDs (e.g. 0x120)");
    return;
  }

  const binA = (idAVal & 0x7FF).toString(2).padStart(11, '0');
  const binB = (idBVal & 0x7FF).toString(2).padStart(11, '0');

  let html = `<div style="margin-bottom:8px; color:var(--cyan); font-weight:700;">11-bit Identifier Arbitration Field:</div>`;
  html += `<table class="tech-tbl" style="font-size:0.84rem;"><thead><tr><th>Bit Index</th><th>Node A (0x${idAVal.toString(16).toUpperCase()})</th><th>Node B (0x${idBVal.toString(16).toUpperCase()})</th><th>Bus State</th><th>Action</th></tr></thead><tbody>`;

  let winnerDecided = false;

  for (let i = 0; i < 11; i++) {
    const bitA = binA[i];
    const bitB = binB[i];
    const busBit = (bitA === '0' || bitB === '0') ? '0' : '1';
    let action = "Matching bits, both transmitting...";
    let rowStyle = "";

    if (!winnerDecided) {
      if (bitA !== bitB) {
        winnerDecided = true;
        if (bitA === '0' && bitB === '1') {
          action = `<span style="color:var(--coral); font-weight:800;">Node B lost arbitration!</span> (Sent 1, saw 0). Node B yields immediately!`;
          rowStyle = "background: rgba(244, 63, 94, 0.15);";
        } else {
          action = `<span style="color:var(--coral); font-weight:800;">Node A lost arbitration!</span> (Sent 1, saw 0). Node A yields immediately!`;
          rowStyle = "background: rgba(244, 63, 94, 0.15);";
        }
      }
    } else {
      action = `<span style="color:var(--text-dim);">Back-off: Winner transmitting payload...</span>`;
    }

    html += `<tr style="${rowStyle}">
      <td>ID Bit ${10 - i}</td>
      <td style="color:${bitA==='0'?'#F43F5E':'#10B981'}; font-weight:700;">${bitA} (${bitA==='0'?'Dom':'Rec'})</td>
      <td style="color:${bitB==='0'?'#F43F5E':'#10B981'}; font-weight:700;">${bitB} (${bitB==='0'?'Dom':'Rec'})</td>
      <td style="color:${busBit==='0'?'#F43F5E':'#10B981'}; font-weight:800;">${busBit} (${busBit==='0'?'DOMINANT':'RECESSIVE'})</td>
      <td>${action}</td>
    </tr>`;
  }

  html += `</tbody></table>`;

  if (idAVal === idBVal) {
    html += `<div style="margin-top:10px; color:var(--amber); font-weight:700;">⚠️ Duplicate Identifier Collision! Two ECUs must never share the same ID in CAN.</div>`;
  } else {
    const winnerName = (idAVal < idBVal) ? `Node A (0x${idAVal.toString(16).toUpperCase()})` : `Node B (0x${idBVal.toString(16).toUpperCase()})`;
    html += `<div style="margin-top:12px; padding:10px 14px; background:#0B1120; border-radius:6px; color:var(--mint); font-weight:700;">
      🏆 Arbitration Winner: ${winnerName}. Lower numerical ID value has higher priority. Bus bandwidth is 100% preserved!
    </div>`;
  }

  document.getElementById('canResultBox').innerHTML = html;
}

function resetCanSim() {
  document.getElementById('canResultBox').innerHTML = `Click <strong>"Run Arbitration Race"</strong> to compare the 11-bit Identifier fields bit-by-bit and observe the exact clock tick where Node B yields control!`;
}

/* =============================================================
   4. ACTIVE FILTER SIMULATOR CANVAS
   ============================================================= */
function recalcFilter() {
  const rK = parseFloat(document.getElementById('fltRes').value);
  const cN = parseFloat(document.getElementById('fltCap').value);

  document.getElementById('fltResVal').textContent = `${rK} kΩ`;
  document.getElementById('fltCapVal').textContent = `${cN} nF`;

  const fcHz = 1 / (2 * Math.PI * (rK * 1000) * (cN * 1e-9));
  if (fcHz >= 1000) {
    document.getElementById('fltFcDisplay').textContent = `${(fcHz / 1000).toFixed(2)} kHz`;
  } else {
    document.getElementById('fltFcDisplay').textContent = `${fcHz.toFixed(1)} Hz`;
  }

  renderFilterCanvas(fcHz);
}

function renderFilterCanvas(fc) {
  const canvas = document.getElementById('filterCanvas');
  const ctx = canvas.getContext('2d');
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  // Background Grid
  ctx.strokeStyle = '#1E293B';
  ctx.lineWidth = 1;
  for (let y = 30; y < h; y += 30) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
  }

  const fSig = 20; // 20Hz sensor
  const fNoise = 400; // 400Hz EMI
  const midY = h / 2;

  // Unfiltered (Red)
  ctx.strokeStyle = '#F43F5E';
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  for (let x = 0; x < w; x++) {
    const t = x / 100;
    const yS = Math.sin(2 * Math.PI * fSig * t * 0.05) * 45;
    const yN = Math.sin(2 * Math.PI * fNoise * t * 0.05) * 20;
    const yTotal = midY - (yS + yN);
    if (x === 0) ctx.moveTo(x, yTotal); else ctx.lineTo(x, yTotal);
  }
  ctx.stroke();

  // Attenuation: H(f) = 1 / sqrt(1 + (f/fc)^2)
  const attenNoise = 1 / Math.sqrt(1 + Math.pow(fNoise / fc, 2));
  const attenSig = 1 / Math.sqrt(1 + Math.pow(fSig / fc, 2));

  // Filtered (Green)
  ctx.strokeStyle = '#10B981';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  for (let x = 0; x < w; x++) {
    const t = x / 100;
    const yS = Math.sin(2 * Math.PI * fSig * t * 0.05) * (45 * attenSig);
    const yN = Math.sin(2 * Math.PI * fNoise * t * 0.05) * (20 * attenNoise);
    const yTotal = midY - (yS + yN);
    if (x === 0) ctx.moveTo(x, yTotal); else ctx.lineTo(x, yTotal);
  }
  ctx.stroke();
}

/* =============================================================
   5. H-BRIDGE POWER STAGE SIMULATOR
   ============================================================= */
function driveHBridge(state, btn) {
  document.querySelectorAll('#motor .bus-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  const q1 = document.getElementById('hbQ1');
  const q2 = document.getElementById('hbQ2');
  const q3 = document.getElementById('hbQ3');
  const q4 = document.getElementById('hbQ4');
  const disp = document.getElementById('hbMotorDisplay');
  const title = document.getElementById('hbExplainTitle');
  const text = document.getElementById('hbExplainText');

  // Reset defaults
  [q1, q2, q3, q4].forEach(el => {
    el.style.color = '#64748B';
    el.textContent = el.textContent.split(':')[0] + ': OFF';
  });

  if (state === 'forward') {
    q1.style.color = '#10B981'; q1.textContent = 'Q1 (High-L): ON';
    q4.style.color = '#10B981'; q4.textContent = 'Q4 (Low-R): ON';
    disp.textContent = '⚡ MOTOR: FORWARD (CLOCKWISE)';
    disp.style.borderColor = 'var(--mint)';
    disp.style.background = 'rgba(16, 185, 129, 0.12)';
    title.textContent = 'State: Forward Drive (Q1 + Q4 Energized)';
    text.textContent = 'Current flows from +V_BUS through High-Side MOSFET Q1, across the motor windings from Left to Right, and through Low-Side MOSFET Q4 to GND. The motor accelerates with full forward torque.';
  } else if (state === 'reverse') {
    q2.style.color = '#06B6D4'; q2.textContent = 'Q2 (High-R): ON';
    q3.style.color = '#06B6D4'; q3.textContent = 'Q3 (Low-L): ON';
    disp.textContent = '⚡ MOTOR: REVERSE (COUNTER-CLOCKWISE)';
    disp.style.borderColor = 'var(--cyan)';
    disp.style.background = 'rgba(6, 182, 212, 0.12)';
    title.textContent = 'State: Reverse Drive (Q2 + Q3 Energized)';
    text.textContent = 'Polarity across the motor is flipped. Current flows from +V_BUS through High-Side MOSFET Q2, across the motor from Right to Left, and returns through Q3 to GND. Motor spins counter-clockwise.';
  } else if (state === 'brake') {
    q3.style.color = '#F59E0B'; q3.textContent = 'Q3 (Low-L): ON (Brake)';
    q4.style.color = '#F59E0B'; q4.textContent = 'Q4 (Low-R): ON (Brake)';
    disp.textContent = '🛑 MOTOR: DYNAMIC BRAKING ACTIVE';
    disp.style.borderColor = 'var(--amber)';
    disp.style.background = 'rgba(245, 158, 11, 0.12)';
    title.textContent = 'State: Dynamic Electric Braking (Q3 + Q4 Shunted)';
    text.textContent = 'Both low-side MOSFETs are turned ON while high-sides remain OFF. The spinning rotor acts as a generator; shorting its terminals forces back-EMF to produce strong opposing mechanical braking torque.';
  } else {
    disp.textContent = '⚡ MOTOR: STOPPED / COASTING';
    disp.style.borderColor = 'var(--primary)';
    disp.style.background = 'rgba(99, 102, 241, 0.1)';
    title.textContent = 'State: Coasting / Idle';
    text.textContent = 'All 4 MOSFET gates are de-energized. The motor terminals float freely, allowing the rotor to spin down gradually under natural mechanical friction.';
  }
}

/* =============================================================
   6. 15-QUESTION CERTIFICATION QUIZ ENGINE
   ============================================================= */
const quizQuestions = [
  {
    cat: 'serial', badge: 'UART 16x Sampling',
    q: 'How does an asynchronous UART receiver accurately sample incoming data bits despite minor clock drift between devices?',
    options: [
      'It samples on a shared external clock wire',
      'It uses a 16× oversampling clock to detect the falling edge of the Start bit and samples at the center (tick 8) using 3-sample majority voting',
      'It requires an ACK packet after every bit transmitted',
      'It automatically shifts to SPI mode when drift occurs'
    ],
    ans: 1,
    explain: 'UART uses a 16× baud generator. When a falling edge is detected on RX, an internal counter verifies the Start bit at tick 8, then samples subsequent data bits at ticks 7, 8, and 9 using 3-sample majority voting to reject noise.'
  },
  {
    cat: 'serial', badge: 'I²C Open-Drain',
    q: 'Why does the I²C bus strictly require external pull-up resistors on both SDA and SCL lines?',
    options: [
      'To step down 5V signals to 3.3V',
      'Because I²C driver pins are Open-Drain; they can only pull lines LOW to 0V and rely on resistors to float lines HIGH to VDD',
      'To terminate differential signal reflections like in CAN',
      'To power connected sensors over the data wire'
    ],
    ans: 1,
    explain: 'I²C pins use Open-Drain NMOS transistors. They actively sink current to GND (0) or turn off to let the pull-up resistor float the line to VDD (1). This enables multi-master Wire-AND arbitration without destructive short circuits.'
  },
  {
    cat: 'serial', badge: 'SPI Mode 0',
    q: 'In SPI Mode 0, what are the exact states of CPOL (Clock Polarity) and CPHA (Clock Phase)?',
    options: [
      'CPOL = 0 (Idles LOW), CPHA = 0 (Sampled on 1st/rising edge)',
      'CPOL = 1 (Idles HIGH), CPHA = 0 (Sampled on 1st/falling edge)',
      'CPOL = 0 (Idles LOW), CPHA = 1 (Sampled on 2nd/falling edge)',
      'CPOL = 1 (Idles HIGH), CPHA = 1 (Sampled on 2nd/rising edge)'
    ],
    ans: 0,
    explain: 'Mode 0 is CPOL=0 (clock rests LOW when idle) and CPHA=0 (data is captured on the leading/first transition, which is the rising edge). This is the most common mode across Flash chips and sensors.'
  },
  {
    cat: 'can_net', badge: 'CAN Arbitration',
    q: 'During CAN bus arbitration between two simultaneously transmitting nodes, how is collision resolved without destroying frames?',
    options: [
      'The node with the faster oscillator frequency claims the channel',
      'Dominant bits (Logic 0) overwrite Recessive bits (Logic 1); a node transmitting a Recessive bit that senses a Dominant bus state immediately yields into listen mode',
      'Both nodes abort transmission and wait a random backoff time like Ethernet CSMA/CD',
      'The MCU master polls each node sequentially'
    ],
    ans: 1,
    explain: 'CAN uses Non-Destructive Bit-wise Arbitration (CSMA/NBA). Dominant (0) physically overwrites Recessive (1). Nodes with lower numerical ID values have more leading dominant zeros, winning priority without losing a single microsecond of bandwidth.'
  },
  {
    cat: 'can_net', badge: 'CAN FD Architecture',
    q: 'What fundamental architectural upgrade does CAN FD introduce over classic CAN 2.0B?',
    options: [
      'Replaces copper twisted pair with optical fiber',
      'Expands payload up to 64 bytes and switches to higher bitrates (2-8 Mbps) during the data phase via the BRS bit',
      'Eliminates the CRC checksum field to save time',
      'Requires master-slave polling only'
    ],
    ans: 1,
    explain: 'CAN FD maintains standard 1 Mbps during arbitration (so propagation delays across long cables are preserved), but switches clock rates via Bit Rate Switch (BRS) up to 8 Mbps for the data payload, expanding payload size from 8 bytes up to 64 bytes.'
  },
  {
    cat: 'can_net', badge: 'CAN Termination',
    q: 'Why are 120 Ω termination resistors placed at the two physical ends of a CAN bus trunk cable?',
    options: [
      'To limit battery draw to 10 mA',
      'To match the characteristic impedance of the twisted-pair cable and suppress signal reflections',
      'To step up differential voltage to 12V',
      'To provide ESD lightning suppression'
    ],
    ans: 1,
    explain: 'At high baud rates, the cable behaves as an RF transmission line. Signal edges reflect off open cable ends and corrupt bits. A 120 Ω resistor at each end (yielding 60 Ω parallel load) absorbs wave energy and eliminates reflections.'
  },
  {
    cat: 'can_net', badge: 'USB 2.0 Enumeration',
    q: 'In USB 2.0 Full-Speed signaling, how does a peripheral device physically signal its connection to the Host?',
    options: [
      'It pulses the 5V VBUS rail three times',
      'It pulls the D+ data line HIGH with an internal 1.5 kΩ resistor to 3.3V',
      'It transmits a Hello packet at 480 Mbps immediately',
      'It grounds the D- pin'
    ],
    ans: 1,
    explain: 'A USB Full-Speed device (12 Mbps) attaches a 1.5 kΩ pull-up resistor to D+. Low-Speed devices (1.5 Mbps) pull up D- instead. The Host senses this voltage divider on its downstream pull-down resistors to detect attachment.'
  },
  {
    cat: 'can_net', badge: 'RMII Ethernet',
    q: 'In embedded systems interfacing with 10/100 Ethernet, what is the primary advantage of RMII over legacy MII?',
    options: [
      'RMII eliminates the need for an external PHY chip',
      'RMII cuts the required MCU pin count from 16 down to 7-9 pins by multiplexing 2-bit data at 50 MHz',
      'RMII transmits over wireless 2.4 GHz',
      'RMII extends maximum cable length from 100m to 1km'
    ],
    ans: 1,
    explain: 'RMII (Reduced Media Independent Interface) uses a 50 MHz reference clock and 2-bit wide TX and RX data lines (TXD[1:0], RXD[1:0]), reducing the interface pin count on the MCU from 16 pins down to just 7-9 pins.'
  },
  {
    cat: 'hardware', badge: 'Flyback Diodes',
    q: 'Why does an inductive relay or solenoid coil strictly require a reverse-biased flyback diode across its terminals?',
    options: [
      'To speed up contact closing time',
      'To safely clamp and recirculate the massive negative back-EMF spike (V = -L di/dt) generated when the driving transistor turns off',
      'To convert AC current into DC current',
      'To illuminate an LED indicator'
    ],
    ans: 1,
    explain: 'Inductors resist abrupt changes in current (V = -L di/dt). When the driving transistor shuts off, the collapsing magnetic field can produce several hundred volts of reverse spike that exceeds the MOSFET breakdown rating. The flyback diode safely recirculates current through the coil.'
  },
  {
    cat: 'hardware', badge: 'H-Bridge Dead-Time',
    q: 'In an H-bridge motor driver, what dangerous condition occurs if High-Side and Low-Side MOSFETs in the same half-bridge conduct simultaneously?',
    options: [
      'Thermal runaway in the rotor core',
      'Shoot-through: A direct dead short from VBUS to GND that destroys the MOSFETs',
      'The motor spins at twice the rated RPM',
      'The back-EMF voltage reverses phase'
    ],
    ans: 1,
    explain: 'Shoot-through occurs when both transistors in a leg conduct at once, shorting VBUS directly to GND. Because MOSFETs take time to turn off due to gate capacitance, MCU PWM timers insert hardware Dead-Time delays.'
  },
  {
    cat: 'hardware', badge: 'Op-Amp In-Amp',
    q: 'What is the primary function of an Instrumentation Amplifier in sensor measurement circuits?',
    options: [
      'To convert analog voltages into binary pulses',
      'To provide extremely high Common-Mode Rejection Ratio (CMRR) and high balanced input impedance for tiny differential signals (e.g. Wheatstone bridges)',
      'To step down 24V industrial sensor signals to 3.3V',
      'To oscillate at a fixed carrier frequency'
    ],
    ans: 1,
    explain: 'Instrumentation amplifiers (typically built with 3 op-amps) amplify tiny microvolt differential signals from sensor bridges while rejecting common-mode noise and 50/60 Hz mains hum that appears on both inputs equally, offering CMRR > 100 dB.'
  },
  {
    cat: 'hardware', badge: 'Anti-Aliasing Filter',
    q: 'According to the Nyquist-Shannon sampling theorem, what is the required relationship between ADC sampling rate (fs) and the maximum input frequency (fmax)?',
    options: [
      'fs <= fmax',
      'fs >= 2 * fmax',
      'fs = fmax / 4',
      'fs = pi * fmax'
    ],
    ans: 1,
    explain: 'The Nyquist criterion states that the sampling frequency must be at least twice the highest frequency component in the analog signal (fs >= 2*fmax) to prevent high-frequency noise from aliasing into the measurement band.'
  },
  {
    cat: 'hardware', badge: 'Level Shifting',
    q: 'In a bidirectional level shifter circuit using a single N-channel MOSFET between 3.3V and 5V buses, what turns the MOSFET on when the 3.3V side pulls LOW?',
    options: [
      'An external microcontroller interrupt',
      'The Gate is fixed at 3.3V; pulling the Source to 0V makes VGS = 3.3V > Vth, conducting the channel to pull the 5V Drain down to 0V',
      'Drain-Source avalanche breakdown',
      'The internal pull-up resistor heats up'
    ],
    ans: 1,
    explain: 'The MOSFET Gate is permanently biased at 3.3V. When the 3.3V device pulls the line LOW (0V), the Source voltage drops to 0V. Hence, VGS = 3.3V - 0V = 3.3V, which exceeds Vth and turns the channel fully ON.'
  },
  {
    cat: 'can_net', badge: 'Wireless LoRaWAN',
    q: 'Which wireless protocol is specifically designed for long-range (2–15 km) low-bandwidth telemetry with multi-year battery life?',
    options: [
      'Wi-Fi 6 (802.11ax)',
      'LoRa / LoRaWAN (Sub-GHz Chirp Spread Spectrum)',
      'Bluetooth Classic',
      'Ultra-Wideband (UWB)'
    ],
    ans: 1,
    explain: 'LoRa uses Chirp Spread Spectrum (CSS) modulation in Sub-GHz unlicensed bands (868/915 MHz). It can decode signals up to 20 dB below the RF noise floor, achieving 15+ km line-of-sight range with multi-year battery life.'
  },
  {
    cat: 'hardware', badge: 'Stepper Microstepping',
    q: 'What technique is used in modern stepper motor drivers to eliminate mechanical resonance, reduce vibration, and produce whisper-quiet rotation?',
    options: [
      'Driving the coils with 120V AC directly',
      'Microstepping: Modulating dual H-bridge currents with sinusoidal and cosinusoidal PWM waveforms',
      'Permanently shunting both motor coils to ground',
      'Increasing the step angle from 1.8° to 90°'
    ],
    ans: 1,
    explain: 'Microstepping subdivides full mechanical steps by modulating coil currents using sinusoidal and cosinusoidal PWM duty cycles (e.g. 1/16, 1/64, 1/256 microstepping), rotating the stator magnetic vector smoothly without violent mechanical shock.'
  }
];

let activeQuizFilter = 'all';
let currentQuizList = [...quizQuestions];
let currentQIndex = 0;
let userQuizScore = 0;
let answeredCurrentQ = false;

function filterQuiz(cat, btn) {
  activeQuizFilter = cat;
  document.querySelectorAll('#quiz .bus-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  if (cat === 'all') currentQuizList = [...quizQuestions];
  else currentQuizList = quizQuestions.filter(q => q.cat === cat);

  restartQuizEngine();
}

function restartQuizEngine() {
  currentQIndex = 0;
  userQuizScore = 0;
  answeredCurrentQ = false;
  document.getElementById('quizPlayerCard').style.display = 'block';
  document.getElementById('quizResultsCard').style.display = 'none';
  renderQuizQuestion();
}

function renderQuizQuestion() {
  answeredCurrentQ = false;
  const q = currentQuizList[currentQIndex];

  document.getElementById('qBadge').textContent = q.badge;
  document.getElementById('qProgress').textContent = `Question ${currentQIndex + 1} of ${currentQuizList.length}`;
  document.getElementById('scoreTracker').textContent = `Score: ${userQuizScore} / ${currentQIndex}`;
  document.getElementById('qTitleText').textContent = q.q;

  const fb = document.getElementById('qFeedbackAlert');
  fb.className = 'feedback-alert';
  fb.textContent = '';

  const nextBtn = document.getElementById('qNextButton');
  nextBtn.disabled = true;
  nextBtn.textContent = (currentQIndex === currentQuizList.length - 1) ? 'View Final Results 🏆' : 'Next Question →';

  const container = document.getElementById('qOptionsContainer');
  container.innerHTML = '';

  const letters = ['A', 'B', 'C', 'D'];
  q.options.forEach((optText, idx) => {
    const btn = document.createElement('button');
    btn.className = 'quiz-opt-btn';
    btn.innerHTML = `<span class="quiz-opt-idx">${letters[idx]}</span><span>${optText}</span>`;
    btn.onclick = () => selectQuizOption(idx);
    container.appendChild(btn);
  });
}

function selectQuizOption(chosenIdx) {
  if (answeredCurrentQ) return;
  answeredCurrentQ = true;

  const q = currentQuizList[currentQIndex];
  const buttons = document.querySelectorAll('.quiz-opt-btn');
  const fb = document.getElementById('qFeedbackAlert');

  buttons.forEach(b => b.disabled = true);

  if (chosenIdx === q.ans) {
    userQuizScore++;
    buttons[chosenIdx].classList.add('correct');
    fb.className = 'feedback-alert show corr';
    fb.innerHTML = `<strong>Correct!</strong> ${q.explain}`;
  } else {
    buttons[chosenIdx].classList.add('wrong');
    buttons[q.ans].classList.add('correct');
    fb.className = 'feedback-alert show inc';
    fb.innerHTML = `<strong>Incorrect.</strong> ${q.explain}`;
  }

  document.getElementById('scoreTracker').textContent = `Score: ${userQuizScore} / ${currentQIndex + 1}`;
  document.getElementById('qNextButton').disabled = false;
}

function advanceQuizQuestion() {
  if (currentQIndex < currentQuizList.length - 1) {
    currentQIndex++;
    renderQuizQuestion();
  } else {
    showQuizFinalResults();
  }
}

function showQuizFinalResults() {
  document.getElementById('quizPlayerCard').style.display = 'none';
  const resCard = document.getElementById('quizResultsCard');
  resCard.style.display = 'block';

  const total = currentQuizList.length;
  const pct = Math.round((userQuizScore / total) * 100);

  document.getElementById('finalScorePct').textContent = `${pct}%`;
  const circumference = 264; // 2 * pi * 42 ~= 263.89
  const offset = circumference - (circumference * pct / 100);
  document.getElementById('finalScoreCircle').style.strokeDashoffset = offset;

  const heading = document.getElementById('finalGradeHeading');
  const feedback = document.getElementById('finalFeedbackText');

  if (pct >= 85) {
    heading.textContent = '🏆 Outstanding Mastery!';
    feedback.textContent = `You scored ${userQuizScore} out of ${total} (${pct}%). You demonstrate industry-level hardware competence in embedded buses, differential arbitration, signal conditioning, and motor power electronics!`;
  } else if (pct >= 60) {
    heading.textContent = '⚡ Strong Foundation!';
    feedback.textContent = `You scored ${userQuizScore} out of ${total} (${pct}%). Good working knowledge of serial protocols and circuit protection. Review CAN arbitration and active filter cutoff calculations.`;
  } else {
    heading.textContent = '📚 Review Recommended';
    feedback.textContent = `You scored ${userQuizScore} out of ${total} (${pct}%). Revisit the interactive SPI waveforms, H-bridge shoot-through protection, and flyback clamping modules above.`;
  }
}

// Initializer
window.addEventListener('DOMContentLoaded', () => {
  generateUartFrame();
  drawSpiWaveform();
  recalcFilter();
  renderQuizQuestion();
});
</script>
</body>
</html>
'''

with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Presentation generated successfully at: {output_path} ({len(html_content)} characters)")
