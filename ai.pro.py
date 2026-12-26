
import random
import matplotlib.pyplot as plt

# Instance A: 3 Patients
instance_A = {
    "P1": [
        ("Triage", 5),
        ("Lab", 12),
        ("Physician", 15),
        ("Discharge", 5)
    ],

    "P2": [
        ("Registration", 4),
        ("Xray", 10),
        ("Physician", 20),
        ("Observation", 30)
    ],

    "P3": [
        ("Triage", 6),
        ("Physician", 18),
        ("Lab", 8),
        ("Discharge", 4)
    ]
}


# Instance B: 8 Patients
instance_B = {
    "P1": [
        ("Triage", 5),
        ("Registration", 4),
        ("Physician", 15),
        ("Discharge", 5)
    ],

    "P2": [
        ("Triage", 6),
        ("Lab", 10),
        ("Physician", 12),
        ("Discharge", 4)
    ],

    "P3": [
        ("Registration", 3),
        ("Xray", 15),
        ("Physician", 20),
        ("Observation", 30)
    ],

    "P4": [
        ("Triage", 4),
        ("Physician", 10),
        ("Lab", 8),
        ("Physician", 6),
        ("Discharge", 3)
    ],

    "P5": [
        ("Triage", 7),
        ("Registration", 5),
        ("Xray", 12),
        ("Observation", 20)
    ],

    "P6": [
        ("Registration", 4),
        ("Triage", 5),
        ("Lab", 15),
        ("Physician", 18),
        ("Observation", 25)
    ],

    "P7": [
        ("Triage", 3),
        ("Physician", 8),
        ("Discharge", 4)
    ],

    "P8": [
        ("Triage", 5),
        ("Xray", 10),
        ("Lab", 9),
        ("Physician", 14),
        ("Discharge", 6)
    ]
}


# Instance C: 15 Patients
instance_C = {
    "P1": [
        ("Triage", 5),
        ("Registration", 4),
        ("Lab", 16),
        ("Physician", 20),
        ("Discharge", 5)
    ],

    "P2": [
        ("Triage", 5),
        ("Registration", 5),
        ("Physician", 13),
        ("Discharge", 3)
    ],

    "P3": [
        ("Triage", 5),
        ("Registration", 5),
        ("Physician", 11),
        ("Lab", 8),
        ("Physician", 5),
        ("Observation", 26)
    ],

    "P4": [
        ("Triage", 6),
        ("Registration", 4),
        ("Physician", 14),
        ("Xray", 13),
        ("Lab", 10),
        ("Physician", 8),
        ("Discharge", 3)
    ],

    "P5": [
        ("Triage", 7),
        ("Registration", 5),
        ("Physician", 20),
        ("Xray", 14),
        ("Lab", 11),
        ("Physician", 7),
        ("Observation", 27)
    ],

    "P6": [
        ("Registration", 3),
        ("Triage", 3),
        ("Xray", 15),
        ("Lab", 11),
        ("Physician", 18),
        ("Discharge", 3)
    ],

    "P7": [
        ("Triage", 6),
        ("Physician", 11),
        ("Lab", 10),
        ("Xray", 13),
        ("Physician", 9),
        ("Discharge", 6)
    ],

    "P8": [
        ("Registration", 5),
        ("Lab", 8),
        ("Physician", 13),
        ("Discharge", 4)
    ],

    "P9": [
        ("Registration", 7),
        ("Xray", 10),
        ("Physician", 13),
        ("Discharge", 4)
    ],

    "P10": [
        ("Registration", 7),
        ("Triage", 4),
        ("Xray", 11),
        ("Physician", 20),
        ("Discharge", 3)
    ],

    "P11": [
        ("Registration", 3),
        ("Triage", 5),
        ("Xray", 15),
        ("Lab", 8),
        ("Physician", 9),
        ("Observation", 30)
    ],

    "P12": [
        ("Triage", 6),
        ("Physician", 18),
        ("Lab", 14),
        ("Physician", 8),
        ("Discharge", 3)
    ],

    "P13": [
        ("Registration", 3),
        ("Triage", 6),
        ("Lab", 8),
        ("Xray", 12),
        ("Physician", 20),
        ("Discharge", 6)
    ],

    "P14": [
        ("Triage", 6),
        ("Registration", 5),
        ("Xray", 13),
        ("Lab", 8),
        ("Physician", 19),
        ("Discharge", 5)
    ],

    "P15": [
        ("Registration", 5),
        ("Triage", 3),
        ("Physician", 13),
        ("Xray", 14),
        ("Lab", 8),
        ("Physician", 5),
        ("Discharge", 6)
    ]
}
# Select Instance
selected_instance = "A"

if selected_instance == "A":
    patients = instance_A
elif selected_instance == "B":
    patients = instance_B
elif selected_instance == "C":
    patients = instance_C
else:
    raise ValueError("Invalid Instance")



# Display patient information

for patient, operations in patients.items():
    print("\n", patient)

    for station, duration in operations:
        print(station, duration)



def decode(chromosome):

    next_operation = {}
    patient_available = {}
    station_available = {}

    for patient in patients:
        next_operation[patient] = 0
        patient_available[patient] = 0

    for patient in patients:
        for station, duration in patients[patient]:
            station_available[station] = 0

    schedule = []

    for patient in chromosome:

        operation_index = next_operation[patient]

        station, duration = patients[patient][operation_index]

        start_time = max(
            patient_available[patient],
            station_available[station]
        )

        end_time = start_time + duration

        schedule.append((patient, station, start_time, end_time))

        patient_available[patient] = end_time
        station_available[station] = end_time

        next_operation[patient] += 1

    makespan = max(patient_available.values())

    return schedule, makespan


population_size = 10
population = []

for i in range(population_size):

    chromosome = []

    for patient in patients:
        for operation in patients[patient]:
            chromosome.append(patient)

    random.shuffle(chromosome)

    population.append(chromosome)

print("\nInitial Population:")

for item in population:
    print(item)

chromosome = population[0]

fitness_values = []

for chromosome in population:

    schedule, makespan = decode(chromosome)

    fitness = makespan

    fitness_values.append(fitness)

    print("Fitness:", fitness)

    best_fitness = min(fitness_values)

best_index = fitness_values.index(best_fitness)

best_chromosome = population[best_index]

print("\nBest Chromosome:", best_chromosome)
print("Best Fitness:", best_fitness)



def selection(population, fitness_values):

    index1 = random.randint(0, len(population) - 1)
    index2 = random.randint(0, len(population) - 1)

    if fitness_values[index1] < fitness_values[index2]:
        return population[index1]
    else:
        return population[index2]

parent1 = selection(population, fitness_values)
parent2 = selection(population, fitness_values)

parent1_fitness = fitness_values[population.index(parent1)]
parent2_fitness = fitness_values[population.index(parent2)]

print("\nParent 1:", parent1)
print("Parent 1 Fitness:", parent1_fitness)

print("\nParent 2:", parent2)
print("Parent 2 Fitness:", parent2_fitness)



def crossover(parent1, parent2):

    point = random.randint(1, len(parent1) - 2) #crossover point

    child = parent1[:point]

    counts = {}

    for patient in patients:
        counts[patient] = child.count(patient)

    for patient in parent2:
        if counts[patient] < len(patients[patient]):
            child.append(patient)
            counts[patient] += 1

    return child

child = crossover(parent1, parent2)

print("\nChild:", child)

for patient in patients:
    print(patient, "Count:", child.count(patient))


def mutation(child):

    mutation_rate = 0.1

    if random.random() < mutation_rate:

        index1 = random.randint(0, len(child) - 1)
        index2 = random.randint(0, len(child) - 1)

        while index1 == index2:
            index2 = random.randint(0, len(child) - 1)

        child[index1], child[index2] = child[index2], child[index1]

    return child

mutated_child = mutation(child)

print("\nMutated Child:", mutated_child)

for patient in patients:
    print(patient, "Count:", mutated_child.count(patient))



generations = 100

best_overall_fitness = float('inf')
best_overall_chromosome = []

best_fitness_history = []
average_fitness_history = []

for generation in range(generations):

    fitness_values = []

    for chromosome in population:
        schedule, makespan = decode(chromosome)
        fitness_values.append(makespan)

    best_index = fitness_values.index(min(fitness_values))
    best_chromosome = population[best_index]
    best_fitness = fitness_values[best_index]

    average_fitness = sum(fitness_values) / len(fitness_values)

    best_fitness_history.append(best_fitness)
    average_fitness_history.append(average_fitness)

    if best_fitness < best_overall_fitness:
        best_overall_fitness = best_fitness
        best_overall_chromosome = best_chromosome.copy()

    if generation == generations - 1:
        break

    new_population = [best_chromosome.copy()]

    while len(new_population) < population_size:

        parent1 = selection(population, fitness_values)
        parent2 = selection(population, fitness_values)

        child = crossover(parent1, parent2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

print("\nBest Chromosome:", best_overall_chromosome)
print("Best Fitness:", best_overall_fitness)

plt.plot(range(1, generations + 1),
         best_fitness_history, label="Best Fitness")

plt.plot(range(1, generations + 1),
         average_fitness_history, label="Average Fitness")

plt.xlabel("Generation")
plt.ylabel("Makespan (minutes)")
plt.title("Convergence Plot")
plt.legend()
plt.grid(True)


def validate_schedule(schedule):

    for patient, station, start, end in schedule:

        if patient not in patients:#NOT IN PATIENT LIST
            return False

        if start < 0 or end <= start: #TIMES
            return False

    for patient in patients:

        patient_operations = []

        for p, station, start, end in schedule:

            if p == patient:
                patient_operations.append((start, end, station))

        patient_operations.sort()

        if len(patient_operations) != len(patients[patient]):
            return False

        previous_end = 0

        for i in range(len(patient_operations)):

            start, end, station = patient_operations[i]

            required_station, duration = patients[patient][i]

            if station != required_station:
                return False

            if end - start != duration:
                return False

            if start < previous_end:
                return False

            previous_end = end

    for i in range(len(schedule)):

        for j in range(i + 1, len(schedule)):

            p1, s1, start1, end1 = schedule[i]
            p2, s2, start2, end2 = schedule[j]

            if s1 == s2:

                if start1 < end2 and start2 < end1:#تداخل
                    return False

    return True


best_schedule, best_makespan = decode(best_overall_chromosome)
if validate_schedule(best_schedule):
    print("Schedule is Valid")
else:
    print("Schedule is Invalid")
plt.figure(figsize=(12, 6))

colors = {}

for i, patient in enumerate(patients):
    colors[patient] = plt.cm.tab20(i)

for patient, station, start, end in best_schedule:

    plt.barh(station, end - start, left=start,
             color=colors[patient], edgecolor="black")

    plt.text((start + end) / 2, station, patient,
             ha="center", va="center")

plt.xlabel("Time (minutes)")
plt.ylabel("Station")
plt.title("Gantt Chart")
plt.tight_layout()
plt.savefig("gantt_chart.png", dpi=300)
plt.show()

plt.show()


def calculate_lower_bound():

    patient_times = []

    for patient in patients:
        total = 0

        for station, duration in patients[patient]:
            total += duration

        patient_times.append(total)

    station_times = {}

    for patient in patients:
        for station, duration in patients[patient]:

            if station not in station_times:
                station_times[station] = 0

            station_times[station] += duration

    max_patient_time = max(patient_times)
    max_station_time = max(station_times.values())

    lower_bound = max(max_patient_time, max_station_time)

    return lower_bound

lower_bound = calculate_lower_bound()

optimality_gap = best_overall_fitness - lower_bound

print("Lower Bound:", lower_bound)
print("Optimality Gap:", optimality_gap)