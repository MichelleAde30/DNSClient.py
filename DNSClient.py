import dns.resolver

# Step 2: Define variables
local_host = "127.0.0.1"
public_dns = "8.8.8.8"
question_type = "A"

# Function to query local DNS server
def query_local_dns_server(domain):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [local_host]

    try:
        answer = resolver.resolve(domain, question_type)
        ip_address = answer[0].to_text()
        return ip_address
    except Exception as e:
        return f"Error: {e}"

# Function to query public DNS server
def query_dns_server(domain):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [public_dns]

    try:
        answer = resolver.resolve(domain, question_type)
        ip_address = answer[0].to_text()
        return ip_address
    except Exception as e:
        return f"Error: {e}"

# Compare function
def compare_dns_servers(domain):
    local_ip = query_local_dns_server(domain)
    public_ip = query_dns_server(domain)

    print(f"Local DNS IP: {local_ip}")
    print(f"Public DNS IP: {public_ip}")

    return local_ip == public_ip

# Step 8: Test the functions
if __name__ == "__main__":
    domains = ["google.com", "nyu.edu", "amazon.com"]

    for domain in domains:
        print(f"\nChecking domain: {domain}")
        result = compare_dns_servers(domain)
        print(f"Match: {result}")
