import pandas as pd
from sklearn.model_selection import train_test_split
import tensorflow as tf

# Load the dataset
dataset = pd.read_csv('footystats.csv')
x = dataset.drop(columns=["goals"])  # Replace "goals" with the actual column name for goals
y = dataset["goals"]

# Split the data
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)

# Build and train the model
model = tf.keras.models.Sequential()
model.add(tf.keras.layers.Dense(256, input_shape=x_train.shape[1:], activation='relu'))
model.add(tf.keras.layers.Dense(256, activation='relu'))
model.add(tf.keras.layers.Dense(1))  # Output layer for regression

model.compile(optimizer='adam', loss='mean_squared_error', metrics=['mae'])
model.fit(x_train, y_train, epochs=100)

# Evaluate the model
loss, mae = model.evaluate(x_test, y_test)
print(f'Mean Absolute Error: {mae}')
