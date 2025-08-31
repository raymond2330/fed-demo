import flwr as fl

# Start the Flower server
if __name__ == "__main__":
    fl.server.start_server(
        server_address="0.0.0.0:8085",   # Listen on all network interfaces
        config=fl.server.ServerConfig(num_rounds=3),  # 3 rounds of training
    )
