# Chemical Kinetics Simulator

This is a Python-based chemical kinetics simulator for zero-order, first-order, and second-order reactions.

The program calculates concentration, conversion, and half-life of a reaction over time. It also generates graphs and saves the simulation results in CSV format.

## Features

- Simulates zero-order, first-order, and second-order reactions
- Calculates concentration with respect to time
- Calculates conversion with respect to time
- Calculates half-life of the reaction
- Generates concentration-time and conversion-time graphs
- Saves output data as CSV files
- Saves generated graphs as PNG images
- Allows multiple simulations in one run
- Includes input validation

## Reaction Orders Supported

### Zero-Order Reaction s

Concentration equation:
C = Ci - kt

conversion equation:
X = kt / ci

Half life:
t1/2 = ci / 2k

### First-order Reaction

concentration equation:
ln(ci) - ln(c) = kt

conversion equation:
X = 1 - exp^(-kt)

Half life:
t1/2 = ln(2) / k

### Second-order Reaction

concentartion equation
1/c - 1 / ci = kt

conversion equation:
X / 1-X = k*ci*t

Half life:
t1/2 = 1 / kci


**INPUTS**

The user enters:

> Initial concentration(mol L^-1)
> Order of reaction
> Rate constant of reaction


**OUTPUTS**

The program generates:

> Time value(s)
> concentration values(mol L^-1)
> conversion values
> Half life of reaction(s)
> CSV result file
> PNG graph file


Technologies used

-Python
-Matplotlib
-CSV module
-Math module
-OS module
-Datetime module


# How to run
Install Matplotlib if it is not already installed:
pip instal matplotlib

Run the python file:
python chemical_kinetics_simulator.py


EXCAMPLES INPUTS

Zero-order reaction:
ci = 20 mol L^-1
K = 0.15 mol L^-1 s^-1

Output:
![alt text](<Screenshot 2026-07-06 212441.png>)

Csv Results:
[text](<Data of chemical kinetics simulator for different order/zero_order_results.csv_results_20260705_224353.csv>)

graph:
![alt text](zero_order_results.csv_graph_20260705_224353.png)



First-order reaction:
ci = 30 mol L^-1
k = o.5 s^-1

Output:
![alt text](<Screenshot 2026-07-06 212111.png>)

Csv Results:
[text](<Data of chemical kinetics simulator for different order/first_order_results.csv_results_20260705_224444.csv>)

graph:
![alt text](first_order_results.csv_graph_20260705_224444.png)


Second-order reaction:
ci = 10 mol L^-1
k = 0.05 L mol^-1 s^-1

Output:
![alt text](<Screenshot 2026-07-06 212909.png>)
![alt text](<Screenshot 2026-07-06 212951.png>)

Csv Result:
[text](<Data of chemical kinetics simulator for different order/second_order_results.csv_results_20260705_224509.csv>)

graph:
![alt text](second_order_results.csv_graph_20260705_224509.png)


Project Purpose
This project was created to understand how concentration and conversion change with time for different chemical reaction orders.
It combines chemical kinetics concepts with Python programming, data export, and graph visualization.

Resume Description
Built a Python-based chemical kinetics simulator for zero, first, and second-order reactions with concentration-time plots, conversion analysis, half-life calculation, input validation, CSV export, and graph saving.


