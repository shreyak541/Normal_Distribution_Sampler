import random
import math

def normal_random(mu=0, sigma=1):
    u1 = random.random()
    u2 = random.random()
    z0 = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
    return mu + sigma * z0

def generate_samples(mu, sigma, n_samples):
    samples = [normal_random(mu, sigma) for i in range(n_samples)]
    return samples

print("                 Normal Distribution Sampler                ")
print("------------------------------------------------------------")

try:
    mu = float(input("\nEnter mean (mu): "))
    sigma = float(input("Enter standard deviation (sigma): "))
    n_samples = int(input("Enter number of samples: "))
    if sigma <= 0 or n_samples <= 0:
        print("Standard deviation and number of samples must be positive.")
        exit()
except ValueError:
    print("Invalid input. Please enter numbers only.")
    exit()

samples = generate_samples(mu, sigma, n_samples)

print(f"\nGenerated {n_samples} samples from N({mu}, {sigma}^2):")
print(samples)

print(f"\nSample Mean: {sum(samples)/n_samples}")
print(f"Maximum value: {max(samples)}")
print(f"Minimum value: {min(samples)}")
