
# Parliament Auction AI System

## Overview
This project builds a **data-driven auction system** that selects the best performing Members of Parliament (MPs) under a fixed budget constraint.

The system calculates a **Parliamentarian Performance Score (PPS)** based on public performance indicators and then uses optimization to select the best team.

---

## Dataset

The dataset contains information for **120 MPs** including:

- Name
- Party
- State
- Attendance
- Questions Asked
- Debates Participated
- Criminal Cases
- Assets
- Age

File:

dataset.csv

---

## Feature Engineering

We compute a **Parliamentarian Performance Score (PPS)** using:

PPS =  
0.35 × Attendance  
0.30 × Questions Normalized  
0.20 × Debates Normalized  
0.15 × Bills Normalized  
− Penalty(Criminal Cases)

Normalization method used: **Min-Max Scaling**

Output dataset:

dataset_scored.csv

---

## Auction Price Model

Base auction price is derived from PPS:

Base Price = 5 + (PPS × 100)

This ensures:
- Fair price distribution
- Higher performing MPs get higher base prices

---

## Optimization Strategy

The team selection problem is solved using **Integer Linear Programming**.

Library used: PuLP

Constraints:

- Select exactly **10 MPs**
- Total cost **≤ ₹500**

Objective:

Maximize total PPS score.

---

## Example Output

Selected Team: 10 MPs

Total Cost: 500  
Total Score: 3.75

---

## Project Structure
