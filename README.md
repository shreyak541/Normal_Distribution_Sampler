# Normal Distribution Sampler

This Python script generates **random samples from a normal (Gaussian) distribution** using the Box-Muller transform.

---

## What Is a Normal Distribution Sampler?

A normal distribution sampler produces numbers that follow a **bell-shaped distribution** defined by:  
- Mean (μ)  
- Standard deviation (σ)  

It is widely used in statistics, simulations, and probabilistic modeling.

**Example:**  
- Mean (μ) = 0, Standard deviation (σ) = 1  
- Number of samples = 5  
- Generated samples: `[0.23, -1.12, 0.58, -0.45, 1.03]`

---

## How It Works

1. Prompts you to enter:  
   - Mean `mu` (μ)  
   - Standard deviation `sigma` (σ > 0)  
   - Number of samples `n_samples` (>0)  
2. Validates inputs.  
3. Generates random numbers using the **Box-Muller transform**:  
   - Converts two uniform random variables into a normally distributed variable.  
4. Collects `n_samples` values.  
5. Prints:  
   - List of generated samples  
   - Sample mean  
   - Maximum and minimum values  

---

## How to Run

Save the file as `normal_distribution_sampler.py` and run it:

```bash
python normal_distribution_sampler.py
