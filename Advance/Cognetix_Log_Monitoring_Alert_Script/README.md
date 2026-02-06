
# Log Monitoring & Alert Script

A Python script that continuously monitors server log files and alerts administrators
about suspicious activities such as multiple failed login attempts.

## Features
- Real-time log monitoring
- Detects repeated failed login attempts
- Console-based alerts
- Audit logging of incidents
- Prevents duplicate alerts

## Technologies Used
- Python
- Regex
- Logging module

## How to Run
1. Ensure server.log exists
2. Run:
   python log_monitor.py
3. Add log entries to server.log to simulate activity

## Notes
- Alerts are triggered after multiple failed attempts from the same IP
- Script can run as a background or scheduled job
