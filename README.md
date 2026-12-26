# Emergency Department Scheduling Using Genetic Algorithm

## 1. Project Overview

This project focuses on optimizing patient scheduling in a hospital Emergency Department (ED) using a Genetic Algorithm (GA).

The system organizes patients according to the sequence of medical services they require and the processing time needed at each station. The main objective is to find an efficient scheduling order that minimizes the total time required to complete all patients' operations.

## 2. Problem Description

The Emergency Department consists of several service stations:

- Triage
- Registration
- Laboratory (Lab)
- X-ray (Xray)
- Physician
- Observation
- Discharge

Each patient has a specific sequence of required services, and each operation has a predefined processing time in minutes.

The scheduling process must satisfy the following constraints:

- Each station can serve only one patient at a time.
- Each patient's operations must be performed in the specified order.
- Each operation must be completed before the patient moves to the next required station.

## 3. Genetic Algorithm Approach

The project uses a Genetic Algorithm to search for an efficient scheduling solution.

The main components include:

- **Chromosome Representation:** Each chromosome represents a sequence of patient IDs, where each patient appears according to the number of operations they require.
- **Initial Population:** A population of candidate chromosomes is generated randomly.
- **Decoding:** Each chromosome is converted into a feasible schedule based on patient availability and station availability.
- **Selection:** Better candidate solutions are selected as parents.
- **Crossover:** Parent chromosomes are combined to generate new candidate solutions.
- **Mutation:** Small changes are introduced into chromosomes to explore different scheduling possibilities.
- **Elitism:** The best solution is preserved when generating a new population.

## 4. Objective Function

The main objective is to minimize the **Makespan**.

Makespan represents the total time required to complete all patients' operations.

The fitness function is:

**Fitness = Makespan**

A lower fitness value indicates a better scheduling solution.

## 5. Technologies Used

- Python
- Random module
- Genetic Algorithm implemented from scratch
- Matplotlib (for visualization, if enabled in the current version)

## 6. Project Structure

```text
Emergency-Department-Scheduling/
│
├── ai.pro.py
├── README.md
└── .gitignore
```

## 7. How to Run

1. Install Python 3.
2. Install the required plotting library if used:

```bash
python -m pip install matplotlib
```

3. Open the project folder in your terminal.
4. Run the program:

```bash
python ai.pro.py
```

## 8. Input Data

The current implementation uses predefined patient data in the `patients` dictionary inside `ai.pro.py`.

Each patient is represented by an ordered list of service stations and their corresponding processing times.

The patient data can be modified to test different scheduling scenarios.

## 9. Expected Output

The program generates scheduling information, including:

- Patient scheduling order.
- Assigned service stations.
- Operation start and end times.
- Makespan.
- Fitness value.

## 10. Project Goal

The overall goal is to improve patient flow in the Emergency Department, reduce the total completion time, and provide an organized schedule while respecting the operational constraints of the hospital.
