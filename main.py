import matplotlib.pyplot as plt
from my_signal import generate_signal
from hadamard import hadamard_transform
from walsh import walsh_transform

# Step 1: Define size (must be power of 2)
N = 8

# Step 2: Generate input signal
x = generate_signal(N)

# Step 3: Apply transforms
y_hadamard = hadamard_transform(x)
y_walsh = walsh_transform(x)

# Step 4: Print outputs
print("Input Signal:\n", x)
print("\nHadamard Transform:\n", y_hadamard)
print("\nWalsh Transform:\n", y_walsh)

# Step 5: Plot results
plt.figure(figsize=(8,6))

plt.subplot(3,1,1)
plt.title("Input Signal")
plt.plot(x)

plt.subplot(3,1,2)
plt.title("Hadamard Transform")
plt.plot(y_hadamard)

plt.subplot(3,1,3)
plt.title("Walsh Transform")
plt.plot(y_walsh)

plt.tight_layout()
plt.show()
