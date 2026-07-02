# MNIST Neural Network from Scratch (NumPy)

A handwritten-digit classifier for the [MNIST](https://en.wikipedia.org/wiki/MNIST_database)
dataset, built **from scratch in NumPy** — no TensorFlow, PyTorch, or scikit-learn. Forward
propagation, backpropagation, and gradient descent are all implemented by hand.

The full implementation lives in [`create_csv.ipynb`](create_csv.ipynb).

## What's inside

- **Data pipeline** — downloads MNIST via [`kagglehub`](https://github.com/Kaggle/kagglehub)
  (`oddrationale/mnist-in-csv`), normalizes pixels to `[0, 1]`, and reshapes into a
  features-as-rows / examples-as-columns layout, saved to `datasets_final/`.
- **`Layer`** — a dense layer with weights/biases and `linear`, `relu`, or `softmax`
  activation, plus forward propagation.
- **`NeuralNetwork`** — stacks layers and implements forward propagation, one-hot encoding,
  **cross-entropy loss**, **backpropagation**, parameter updates via **gradient descent**,
  a `train(epochs, learning_rate)` loop, test-set accuracy, and weight saving (`pickle`).
- **Visualization** — render any digit as ASCII art and eyeball model predictions.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Open [`create_csv.ipynb`](create_csv.ipynb) and run the cells top to bottom:

1. The first cells **auto-download** MNIST via `kagglehub` (no manual download needed) and
   write the processed CSVs to `datasets_final/`.
2. Later cells build the network, train it, and print the test-set accuracy.

> **Note:** if the `datasets_final/` folder doesn't exist yet, create it before running the
> cell that saves the processed CSVs (`mkdir datasets_final`).

## Data

The datasets are **not** committed to this repo (they're large and freely available) — they
are regenerated automatically by running the notebook, which fetches MNIST from Kaggle.

## Project structure

```
.
├── create_csv.ipynb   # data pipeline + the full neural-network implementation
├── main.py            # early scratch stub (a bare Node class); not the entry point
├── requirements.txt
└── .gitignore
```
