import dns.resolver

# Step 2: Define variables
local_host = "127.0.0.1"
real_name_server = "8.8.8.8"
question_type = "A"

# Function to query local DNS server
def query_local_dns_server(domain, question_type):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [local_host]

    try:
        answer = resolver.resolve(domain, question_type)
        return answer[0].to_text()
    except Exception as e:
        return f"Error: {e}"

# Function to query public DNS server
def query_dns_server(domain, question_type):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [real_name_server]

    try:
        answer = resolver.resolve(domain, question_type)
        return answer[0].to_text()
    except Exception as e:
        return f"Error: {e}"

# Compare function
def compare_dns_servers(domain, question_type):
    local_ip = query_local_dns_server(domain, question_type)
    public_ip = query_dns_server(domain, question_type)

    print(f"Local DNS IP: {local_ip}")
    print(f"Public DNS IP: {public_ip}")

    return local_ip == public_ip

# Step 8: Test the functions
if __name__ == "__main__":
    domains = ["google.com", "nyu.edu", "amazon.com"]

    for domain in domains:
        print(f"\nChecking domain: {domain}")
        result = compare_dns_servers(domain, question_type)
        print(f"Match: {result}")       
