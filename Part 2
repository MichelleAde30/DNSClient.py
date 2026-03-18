import socket

# DNS records (must match expected values from Part 1 tests)
dns_records = {
    "example.com": "192.168.1.100",
    "google.com": "111.111.111.111",
    "yahoo.com": "98.137.246.7",
    "nyu.edu": "222.222.222.222",
    "safebank.com": "12.210.12.210",
    "legitsite.com": "10.10.10.10"
}

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to localhost (use 53 if allowed, otherwise 8053)
server_socket.bind(("127.0.0.1", 53))

print("DNS Server is running on 127.0.0.1:53...")

while True:
    # Receive data
    data, client_address = server_socket.recvfrom(512)

    try:
        # Decode incoming request (simplified for lab)
        domain = data.decode().strip()
        print(f"Received query for: {domain}")

        # Lookup DNS record
        if domain in dns_records:
            response = dns_records[domain]
        else:
            response = "0.0.0.0"

        # Send response back to client
        server_socket.sendto(response.encode(), client_address)

    except Exception as e:
        print(f"Error: {e}")
