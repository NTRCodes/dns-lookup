# DNS Lookup Tool

A command-line DNS reconnaissance tool written in Python. Queries multiple DNS record types for any domain and displays the results in a clean, color-coded terminal interface.

---

## Features

- Queries **A, MX, CNAME, TXT, and NS** records in a single run
- Accepts a domain as a **CLI argument** or via **interactive prompt**
- Color-coded output for fast readability
- Graceful error handling — NXDOMAIN, timeouts, and unreachable nameservers all produce clear messages instead of stack traces
- MX records display with priority values
- TXT records are decoded and quoted cleanly
- All results sorted alphabetically for consistency

---

## Example Output

```text
--------------------------------------------------
  DNS Lookup Tool
--------------------------------------------------

Querying records for github.com...

Domain: github.com

  A
    140.82.112.4

  MX
    priority=0  github-com.mail.protection.outlook.com.

  CNAME
    (no records found)

  TXT
    "MS=ms44452932"
    "apple-domain-verification=RyQhdzTl6Z6x8ZP4"
    "google-site-verification=82Le34Flgtd15ojYhHlGF_6g72muSjamlMVThBOJpks"
    "v=spf1 ip4:192.30.252.0/22 include:spf.protection.outlook.com ..."

  NS
    dns1.p08.nsone.net.
    dns2.p08.nsone.net.
    ns-1283.awsdns-32.org.
    ns-421.awsdns-52.com.

--------------------------------------------------
```

---

## Installation

**Requirements:** Python 3.10+

```bash
# Clone the repository
git clone https://github.com/NTRCodes/dns-lookup.git
cd dns-lookup

# Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1       # Windows
source venv/bin/activate           # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

---

## Usage

```bash
# Pass the domain as an argument
python dns_lookup.py example.com

# Or run interactively
python dns_lookup.py
Enter domain: example.com
```

---

## Tech Stack

| Tool | Purpose |
| --- | --- |
| Python 3.10+ | Core language |
| [dnspython](https://www.dnspython.org/) | DNS query library |

---

## Roadmap

- [ ] Export results to JSON or CSV
- [ ] WHOIS lookup integration
- [ ] Batch mode — query multiple domains from a file
- [ ] Reverse DNS (PTR record) lookups
- [ ] SOA record support
- [ ] DNSSEC validation status

---

## License

MIT
