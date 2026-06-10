#!/usr/bin/env python3
"""DNS lookup tool — queries A, MX, CNAME, TXT, and NS records for a domain."""

import sys
import dns.resolver
import dns.exception


RECORD_TYPES = ["A", "MX", "CNAME", "TXT", "NS"]

# Terminal color codes
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
RESET  = "\033[0m"
BOLD   = "\033[1m"
DIM    = "\033[2m"


def banner():
    print(f"\n{BOLD}{CYAN}{'-' * 50}{RESET}")
    print(f"{BOLD}{CYAN}  DNS Lookup Tool{RESET}")
    print(f"{BOLD}{CYAN}{'-' * 50}{RESET}\n")


def query_records(domain: str, record_type: str) -> list[str]:
    """Return a list of string results for the given record type, or empty list."""
    try:
        answers = dns.resolver.resolve(domain, record_type)
    except dns.resolver.NXDOMAIN:
        raise SystemExit(f"{RED}Error:{RESET} Domain '{domain}' does not exist (NXDOMAIN).")
    except dns.resolver.NoAnswer:
        return []
    except dns.resolver.NoNameservers:
        return [f"{DIM}(no nameservers could be reached){RESET}"]
    except dns.exception.Timeout:
        return [f"{YELLOW}(query timed out){RESET}"]
    except dns.exception.DNSException as exc:
        return [f"{RED}(error: {exc}){RESET}"]

    results = []
    for rdata in sorted(answers, key=lambda r: str(r)):
        if record_type == "MX":
            results.append(f"priority={rdata.preference}  {rdata.exchange}")
        elif record_type == "TXT":
            # TXT records come as bytes chunks; join and decode
            parts = b"".join(rdata.strings).decode("utf-8", errors="replace")
            results.append(f'"{parts}"')
        else:
            results.append(str(rdata))

    return results


def display_results(domain: str, results: dict[str, list[str]]):
    print(f"{BOLD}Domain:{RESET} {GREEN}{domain}{RESET}\n")

    for rtype, records in results.items():
        header = f"  {BOLD}{rtype}{RESET}"
        print(f"{header}")
        if records:
            for record in records:
                print(f"    {record}")
        else:
            print(f"    {DIM}(no records found){RESET}")
        print()

    print(f"{DIM}{'-' * 50}{RESET}\n")


def lookup(domain: str):
    domain = domain.strip().rstrip(".")
    if not domain:
        raise SystemExit(f"{RED}Error:{RESET} Empty domain provided.")

    print(f"\n{DIM}Querying records for {domain}...{RESET}\n")

    results = {}
    for rtype in RECORD_TYPES:
        results[rtype] = query_records(domain, rtype)

    display_results(domain, results)


def main():
    banner()

    if len(sys.argv) > 1:
        domain = sys.argv[1]
    else:
        try:
            domain = input(f"{BOLD}Enter domain:{RESET} ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            raise SystemExit(0)

    lookup(domain)


if __name__ == "__main__":
    main()
