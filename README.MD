BGP Traffic Engineering & Convergence Tracker

This project is a hands-on exploration of BGP automation, combining traffic engineering with real-time monitoring and adaptive path selection. It ties together ExaBGP, Netmiko, and Linux monitoring agents to create a closed-loop system that reacts automatically to network conditions.

What It Does:

Closed-Loop Automation
Linux agents continuously measure ISP performance with iperf3. When performance issues are detected, the system pushes new BGP routes through a UNIX socket to ExaBGP.

iBGP Convergence Tracking
Uses netmiko to track and ensure the propagation of manipulated traffic

Event Logging & Root Cause Diagnosis
Every routing inconsistency or convergence delay is logged, making it easier to troubleshoot and remediate network events.

Tech Stack

ExaBGP → inject and manipulate BGP routes dynamically

Netmiko → monitor iBGP convergence across routers

iperf3 → measure live ISP performance

Linux agents + UNIX socket → closed-loop automation