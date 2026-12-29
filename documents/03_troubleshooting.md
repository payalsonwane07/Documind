# 03 Electrical Troubleshooting Guide for Facility Teams

General rule for every case below: isolate and lock out first, verify dead with a tester before touching, wear the right PPE, and involve a qualified electrician for anything beyond simple checks. Never bypass or upsize a protective device to make a fault "go away".

## Q1. An MCB trips immediately when switched on. What should I check?
**Likely causes:** A short circuit or earth fault in the wiring or in a connected appliance.
**Steps:** (1) Switch off and isolate all loads on that circuit. (2) Reset the MCB with no load. If it still trips, the fault is in the wiring, a socket or a junction box. (3) If it holds, connect loads one at a time to find the faulty appliance. (4) Use an insulation resistance (megger) test on the circuit, with sensitive electronics disconnected.
**Do not:** Fit a larger MCB. The fault is still there.

## Q2. An MCB trips after running for some time. What does that mean?
**Likely causes:** Overload (load above the rating), a loose or hot connection raising the temperature, high ambient temperature in a crowded panel, or a worn breaker.
**Steps:** (1) Measure actual current with a clamp meter and compare it with the MCB rating. (2) Check for hot terminals and discoloured insulation. (3) If the load is genuinely higher, move loads to another circuit or upgrade the circuit properly (cable and breaker together).
**Rule:** The breaker rating must not exceed the cable's current capacity.

## Q3. An RCCB keeps tripping. How do I find the leakage?
**Likely causes:** Insulation leakage to earth from damaged cables, moisture (rain, water leaks, washing areas), heating elements, neutral touching earth downstream, a neutral shared between two RCCBs, or total small leakage from many electronic loads. Surges can also cause nuisance trips.
**Steps:** (1) Switch off all MCBs behind the RCCB, reset the RCCB. If it trips with nothing connected, the RCCB or its wiring is at fault. (2) Switch circuits on one by one; the one that trips has the leakage. (3) On that circuit disconnect loads one by one and test insulation resistance. (4) Check that no neutral is shared and no neutral is touching earth.
**Do not:** Bypass the RCCB. It is the shock protection.

## Q4. Lights are flickering or dimming. What are the possible causes?
**Likely causes:** Loose connection or loose neutral; voltage dips when a large load starts (for example an AC compressor); excessive voltage drop in a long cable; poor LED drivers or dimmers.
**Steps:** (1) Check if flicker matches the start of a big motor. If yes, the supply or cable is weak. (2) Measure voltage at the load while the load is running. (3) Check and tighten connections at the board and the lamp circuit.
**Warning:** A broken or loose neutral in a three-phase four-wire system can raise the voltage on one phase well above 230 V (even toward 400 V) and damage equipment. Treat sudden over-voltage on single-phase loads as urgent and isolate.

## Q5. A motor is overheating or tripping on overload. What should I check?
**Likely causes:** Mechanical overload or jammed driven equipment; low supply voltage; unbalanced phases or single phasing; poor ventilation or dirty cooling fins; failing bearings; too many starts per hour; a wrongly set overload relay.
**Steps:** (1) Measure the current in all three phases and compare with the nameplate. (2) Measure voltage at the motor terminals under load. (3) Check the current balance: a small voltage imbalance produces a much larger current imbalance. (4) Check the shaft and bearings for noise, heat and vibration. (5) Clean ventilation paths.
**Do not:** Raise the overload setting above the nameplate current.

## Q6. A socket or plug is hot, discoloured or smells of burning.
**Likely causes:** Loose terminal, poor contact in the socket, overloaded socket (heaters, geysers on light sockets), damaged cable insulation.
**Steps:** (1) Switch off and isolate the circuit immediately. (2) Inspect for melted plastic and blackened contacts. (3) Replace the socket or plug; re-terminate the cable, trimming back damaged insulation. (4) Check the load against the socket rating; use dedicated circuits for high-power appliances.
**Prevention:** Include thermal imaging in routine checks.

## Q7. One phase is missing in a three-phase panel. What should I check?
**Likely causes:** A blown fuse or a single pole tripped, a loose lug or contactor contact, or a supply problem upstream.
**Steps:** (1) Have a competent person measure phase-to-phase (about 415 V) and phase-to-neutral (about 230 V) at the incomer with a proper meter. (2) Work from the incomer downward to find where a phase is lost. (3) Stop three-phase motors to prevent single phasing damage until fixed.
**Note:** Single phasing quickly overheats motors. Phase failure relays reduce the risk.

## Q8. Voltage is low at the equipment end. What is the cause?
**Likely causes:** Excess voltage drop in a long or undersized cable, an overloaded transformer, loose connections, or a wrong transformer tap or supply issue.
**Steps:** (1) Measure voltage at the source and at the load while the load is running. The difference is the drop. (2) Compare the drop with allowed limits (commonly a few percent). (3) Fix by larger cable, shorter route, load balancing, or tap adjustment by the authorised person.

## Q9. People feel a tingling or shock on a metal body. What do I do?
**Likely causes:** Earth fault or leakage current, a poor or missing earth connection, a broken earth conductor, or neutral-earth problems.
**Steps:** (1) Stop using the equipment, isolate and tag it. (2) A qualified person should test earth continuity and earth resistance and check insulation. (3) Check the RCCB operation. (4) Do not return the equipment to service until the fault is repaired and the earth is verified.
**Warning:** Even a mild tingle is a sign of a dangerous fault.
