import random


# 1. Gene class
class Gene:
    def __init__(self, value=None):
        self.value = random.randint(0, 1) if value is None else value

    def mutate(self):
        self.value = 1 - self.value

    def __str__(self):
        return str(self.value)


# 2. Chromosome class
class Chromosome:
    def __init__(self):
        self.genes = [Gene() for _ in range(10)]

    def mutate(self):
        for gene in self.genes:
            if random.random() < 0.5:
                gene.mutate()

    def is_all_ones(self):
        return all(gene.value == 1 for gene in self.genes)

    def __str__(self):
        return "".join(str(gene) for gene in self.genes)


# 3. DNA class
class DNA:
    def __init__(self):
        self.chromosomes = [Chromosome() for _ in range(10)]

    def mutate(self):
        for chromosome in self.chromosomes:
            if random.random() < 0.5:
                chromosome.mutate()

    def is_all_ones(self):
        return all(
            chromosome.is_all_ones()
            for chromosome in self.chromosomes
        )

    def __str__(self):
        return "\n".join(str(chromosome) for chromosome in self.chromosomes)


# 4. Organism class
class Organism:
    def __init__(self, dna, environment):
        self.dna = dna
        self.environment = environment

    def mutate(self):
        if random.random() < self.environment:
            self.dna.mutate()

    def is_successful(self):
        return self.dna.is_all_ones()


# 5. Create a population of organisms
population_size = 100
mutation_probability = 0.5
max_generations = 10000

organisms = [
    Organism(DNA(), mutation_probability)
    for _ in range(population_size)
]


# Count the number of genes containing 1
def count_ones(dna):
    return sum(
        gene.value
        for chromosome in dna.chromosomes
        for gene in chromosome.genes
    )


# 6. Run the experiment
generation = 0
best_ones = 0

while generation < max_generations:
    generation += 1

    for organism in organisms:
        organism.mutate()

        ones = count_ones(organism.dna)

        if ones > best_ones:
            best_ones = ones

        if organism.is_successful():
            print("Successful organism found!")
            print("Generations:", generation)
            print("Number of ones:", ones)
            print("Final DNA:")
            print(organism.dna)
            break

    else:
        continue

    break

else:
    print("Maximum generations reached.")
    print("Generations:", generation)
    print("Best number of ones:", best_ones)
    print("Out of 100 genes.")
