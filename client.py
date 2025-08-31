import flwr as fl
import tensorflow as tf
from tensorflow import keras

# 1. Define a simple model
def get_model():
    model = keras.Sequential([
        keras.layers.Flatten(input_shape=(28, 28)),
        keras.layers.Dense(128, activation="relu"),
        keras.layers.Dense(10, activation="softmax"),
    ])
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model

model = get_model()

# 2. Load local dataset
# Each client uses different subsets to simulate "private data"
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Just to simulate "different data on each client"
import os
client_id = os.getenv("CLIENT_ID", "1")   # Set CLIENT_ID env variable
if client_id == "1":
    x_train, y_train = x_train[:30000], y_train[:30000]
elif client_id == "2":
    x_train, y_train = x_train[30000:], y_train[30000:]

# 3. Define the Flower client
class FlowerClient(fl.client.NumPyClient):
    def get_parameters(self, config):
        return model.get_weights()

    def fit(self, parameters, config):
        model.set_weights(parameters)
        model.fit(x_train, y_train, epochs=1, batch_size=32, verbose=0)
        return model.get_weights(), len(x_train), {}

    def evaluate(self, parameters, config):
        model.set_weights(parameters)
        loss, acc = model.evaluate(x_test, y_test, verbose=0)
        return loss, len(x_test), {"accuracy": acc}

# 4. Connect to server
if __name__ == "__main__":
    fl.client.start_client(
        server_address="192.168.254.158:8085",
        client=FlowerClient().to_client(),
    )
