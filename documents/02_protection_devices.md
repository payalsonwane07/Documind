# 02 Protection Devices (MCB, RCCB, MCCB, fuses, motor protection, SPD)

Scope: how protection devices work, how to choose and check them. Verify with the manufacturer's datasheets and your local code.

## Q1. What is the difference between MCB, MCCB, ACB and fuse, and where is each used?
**Answer:** MCB (miniature circuit breaker): small ratings (commonly up to about 125 A), fixed trip settings, used in distribution boards for final circuits. MCCB (moulded case circuit breaker): higher ratings (commonly up to about 1600 A), often adjustable overload and short-circuit settings, used for sub-mains and feeders. ACB (air circuit breaker): largest ratings (commonly 630 A to several thousand amps), adjustable protection, used at main incomers. Fuse: one-time device that melts; HRC fuses have very high breaking capacity and are often used with motor starters.
**Rule:** Choose by current rating, breaking capacity, and the need for adjustable settings or relay protection.

## Q2. What do B, C and D curves on an MCB mean and which should I choose?
**Answer:** The curve tells at what multiple of rated current the instantaneous (magnetic) trip operates: B curve about 3 to 5 times rated current; C curve about 5 to 10 times; D curve about 10 to 20 times.
**Use:** B for lighting and resistive loads, long cable runs; C for general power, IT loads and small motors with moderate inrush; D for high inrush loads such as transformers, welding sets and large motors.
**Common mistake:** Using a B curve on equipment with high inrush causes nuisance tripping when switched on. Using D everywhere can fail to trip quickly enough on long cables at the far end.

## Q3. How does an RCCB work, and what are its sensitivity and types?
**Answer:** An RCCB (also RCD) compares live and neutral current. If the difference (leakage to earth) exceeds its rating it trips quickly. 30 mA is the common rating for protection against electric shock; 100 mA or 300 mA is used for fire protection or equipment protection.
**Types:** Type AC for pure sinusoidal leakage; Type A also handles pulsating DC leakage (common with electronics); Type B for smooth DC leakage such as VFDs and EV chargers.
**Limits:** An RCCB does not protect against overload or short circuit, so it needs an MCB or fuse upstream (or use an RCBO). Press the test button regularly, commonly monthly.
**Common mistake:** Sharing one neutral between two RCCBs causes unexplained tripping.

## Q4. What is breaking capacity and how do I check it with a worked example?
**Answer:** Breaking capacity (in kA) is the highest fault current a breaker can safely interrupt. It must be higher than the prospective short-circuit current at the point where it is installed.
**Example:** A 1000 kVA, 415 V transformer with 5 percent impedance. Full-load current = 1000 / (1.732 × 0.415) = 1391 A. Maximum fault current at the secondary is about 1391 / 0.05 = 27.8 kA. The main breaker must have a breaking capacity above this, for example 35 kA or 50 kA.
**Note:** Fault level falls as you move away from the transformer because of cable impedance, but check every board.

## Q5. What is protection discrimination (selectivity) and why does it matter?
**Answer:** Discrimination means only the breaker closest to the fault trips, and upstream breakers stay on, so the outage is limited. Achieve it with correct ratings, time grading on adjustable breakers, and manufacturer selectivity tables.
**Common mistake:** Fitting an upstream and downstream breaker of similar size, so a small fault shuts a whole floor. Use manufacturer discrimination tables to confirm.

## Q6. When should I use HRC fuses?
**Answer:** HRC (high rupturing capacity) fuses interrupt very high fault currents quickly and are used in motor starters, switch-fuse units and where fault levels are high. Motor-rated types (for example aM) tolerate starting currents; general types (for example gG) protect cables.
**Rules:** Replace a blown fuse only with the same type and rating, and find the cause first. Never use wire or foil as a substitute.

## Q7. How should I protect a three-phase motor?
**Answer:** Use a short-circuit device (MPCB, MCCB or HRC fuses) plus an overload relay, set to the motor full-load current from the nameplate. Consider phase failure and phase unbalance protection for important motors.
**Example:** A motor with a nameplate of 21 A: set the overload relay near 21 A, not at the breaker rating.
**Rule of thumb:** Full-load current at 415 V is roughly 1.8 to 2 A per kW; use it for a first estimate, then confirm with the nameplate.
**Common mistake:** Setting the overload relay too high to avoid nuisance trips hides a real problem such as low voltage or a mechanical fault.

## Q8. What are SPD Types 1, 2 and 3 and where are they installed?
**Answer:** An SPD (surge protective device) diverts transient overvoltages from lightning or switching to earth. Type 1 is for the main incomer where a building has external lightning protection or direct lightning risk. Type 2 is for distribution boards (the common type on floors). Type 3 is for sensitive equipment at the point of use.
**Notes:** Check the status indicator regularly and replace after major surges. A good low-resistance earth is essential for an SPD to work. Provide the backup protection recommended by the manufacturer.
