# IT Service Desk Runbook

## 1. Triage & Escalation Matrix
- L1 Service Desk handles password resets, MFA resets, VPN client reinstall, mailbox quota checks, and peripheral issues.
- L2 Desktop/Network Engineering handles OS corruption, hardware diagnostics, gateway failures, and firewall exceptions.
- L3 Security & Cloud Engineering handles P1 outages, compromised credentials, ransomware alerts, and POS network isolation.
- Security Incidents are escalated directly to the Security Operations Center (SOC) without delay.

## 2. Email Troubleshooting
Verify mailbox quota, and test the web client. For widespread incidents, do not ask each user to reinstall software; escalate the suspected service incident. Check mail flow rules and quarantined messages in the admin console if delivery fails.

## 3. VPN & Remote Connectivity
Confirm user has internet access and endpoint firewall is enabled. Verify MFA approval in the identity logs. If one gateway fails, switch to secondary corporate gateway. Collect NovaSecure client logs before escalating to L2 Network Engineering.

## 4. Laptop Performance
For a slow laptop, first check CPU, memory, storage free space, startup applications, operating system updates, and endpoint security scan status. Do not disable security agents as a troubleshooting shortcut. Escalate when hardware diagnostics report failure or repeated shutdowns continue after software remediation.

## 5. Ticket Priority
P1: company-wide outage or critical security incident. P2: major team blocked with no workaround. P3: individual user blocked or degraded with limited workaround. P4: standard request, information request, or low-impact issue.

## 6. Lost or Stolen Laptop
Immediately report a lost or stolen company laptop to the IT Service Desk and your manager. Provide the device asset tag if available and the last known location. IT will initiate device lock/wipe procedures and coordinate with Security. Do not attempt to remotely recover the device yourself.

## 7. Account Lockout & MFA Recovery
After five failed login attempts, verify identity using employee ID and manager confirmation. Unlock account in identity portal and issue temporary MFA recovery code valid for 15 minutes. Log all resets in the audit database.

## 8. POS & Store Incident Handling
If a single POS lane fails, guide store lead through approved terminal reboot and check network uplink. If multiple lanes or card payments fail, declare P1, notify Retail IT on-call, and instruct store staff to use offline manual backup procedures if authorized by Finance.