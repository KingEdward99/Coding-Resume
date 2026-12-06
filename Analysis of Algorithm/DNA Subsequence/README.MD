# Project: Mitigating Diabetes in African Americans Through Algorithmic Analysis of Genomic Data

 

**Course:** Analysis of Algorithms

**Author:** [Your Name]

**Date:** November 25, 2026

 

## 1. Overview

 

This project explores the application of fundamental computer science algorithms to address the public health challenge of diabetes within the African American community. Using a public health dataset containing genomic information, this C++ project aims to implement and analyze various algorithms for pattern recognition, data clustering, and sequence analysis.

 

The primary goal is not to create a clinical diagnostic tool, but to serve as an academic exploration into how classical algorithms can be applied to modern bioinformatics problems, with a focus on efficiency, scalability, and the interpretation of results.

 

## 2. Project Objectives

 

- **Implement** a set of classical algorithms in C++ for processing and analyzing genomic data.

- **Analyze** the performance (time and space complexity) of these algorithms on a real-world-inspired dataset.

- **Identify** potential patterns or correlations in the data that could be relevant to diabetes research.

- **Document** the entire process, from data cleaning to final analysis, in a comprehensive report.

 

## 3. Methodology & Algorithms

 

The project is structured as a pipeline of data processing and analysis steps, with each step focusing on a specific algorithmic technique.

 

| Phase | Description | Algorithms to Implement |

| :--- | :--- | :--- |

| **Data Preprocessing** | Parsing and cleaning raw data files to extract relevant genomic sequences and patient metadata. | • String Searching (e.g., Boyer-Moore)<br>• Hashing for data indexing |

| **Sequence Analysis** | Aligning DNA sequences to identify similarities and variations between individuals. | • Dynamic Programming (e.g., Smith-Waterman for local alignment) |

| **Patient Cohort Analysis** | Grouping individuals based on their genetic profiles to identify patient subgroups. | • Clustering (e.g., k-Means Clustering) |

| **Pattern Recognition** | Identifying co-occurring genetic markers that may be associated with the disease. | • Graph Algorithms (e.g., Bron-Kerbosch for clique detection) |

 

## 4. Dataset

 

The project will utilize a hypothetical public health dataset consisting of 100 African American individuals (50 men, 50 women).

 

- **Size:** 100 samples

- **Demographics:**

    - 25 individuals aged 0-20

    - 25 individuals aged 20-40

    - 25 individuals aged 40-60

    - 25 individuals aged 60-80

 

**Disclaimer:** This dataset size is suitable for academic analysis of algorithm performance but is not large enough to draw statistically significant clinical conclusions. This limitation will be discussed in the final analysis.

 

## 5. Getting Started

 

### Prerequisites

 

- A C++ compiler (e.g., g++, Clang)

- `make` (optional, for convenience)

 

### Compilation & Execution

 

1.  **Clone the repository:**

    ```bash

    git clone [your-repository-link]

    cd [repository-name]

    ```

 

2.  **Compile the source code:**

    ```bash

    g++ -std=c++17 src/main.cpp -o build/main

    ```

 

3.  **Run the analysis:**

    ```bash

    ./build/main --data data/processed_data.csv --algorithm [smith-waterman | kmeans]

    ```

    *(Note: Command-line arguments are an example and will be finalized during development.)*

 

## 6. Project Roadmap

 

- **Month 1 (Completed):** Project Scoping, Data Acquisition, and Environment Setup.

- **Month 2 (In Progress):** Implementation and testing of the sequence alignment algorithm.

- **Month 3 (Upcoming):** Implementation of clustering/graph algorithms and integration.

- **Month 4 (Upcoming):** Final analysis, performance profiling, and report write-up.