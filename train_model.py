import csv
import tensorflow as tf
from keras.models import Sequential
from keras.layers import Dense
import numpy as np
from sklearn.linear_model import LinearRegression


names = []
values = []

with open("data.csv", "r", encoding="UTF-8") as f:
    reader = csv.reader(f)
    for line in reader:
        names.append(line[1])
        values.append(float(line[2])/100)

values = np.asarray(values)

#vectorize, not conflating the characters in any way
num = 0
chars_used = dict()
for name in names:
    for c in name:
        if not c in chars_used:
            chars_used[c] = num
            num += 1
vectorized = []
for name in names:
    occurence_vector = [0.0]*num
    for c in name:
        occurence_vector[chars_used[c]] += 1.0
    vectorized.append(np.asarray(occurence_vector))
vectorized = np.asarray(vectorized)
#now, normalize the inputs
mean_vec = np.mean(vectorized,axis=0)
vectorized -= mean_vec
std_vec = np.std(vectorized,axis=0)
vectorized /= std_vec

network = Sequential()
layer_count = num
neuron_count = num
network.add(Dense(neuron_count, activation='sigmoid', input_dim=num))
for i in range(layer_count):
    network.add(Dense(neuron_count, activation='softplus'))
network.add(Dense(1, activation='sigmoid'))
network.compile(loss='mse', optimizer=tf.keras.optimizers.SGD(learning_rate=0.1))
history = network.fit(vectorized, values, epochs=100, validation_split=0.5, verbose=True)
prediction = network.predict(vectorized)

for i in range(len(prediction)):
    print(values[i],"\t",prediction[i])