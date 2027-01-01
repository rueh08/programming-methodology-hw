# Exercise 1: Algorithms & Flowcharts (Week 1)

**Student:** Ruqayah Hasanain Mohammed  
**University:** Al-Farabi University – Department of Computer Engineering (Stage 1, Section C)  
**Course:** Programming Methodology – Dr. Mustafa

> Note: All 4 Week 1 exercises have also been converted to executable Python files (`.py`) in the repository root.

---

## 1. Temperature Conversion (Celsius → Fahrenheit)
**Python file:** [`../ex1_01_temperature.py`](../ex1_01_temperature.py)

### Algorithm
1. **Start**
2. Read temperature in Celsius (`C`).
3. Compute `F = (9 / 5) * C + 32`.
4. Print `F`.
5. **End**

### Flowchart (PNG & Mermaid)
![Temperature Flowchart](01_temperature_flowchart.png)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read Celsius (C)"/]
    B --> C["F = (9 / 5) × C + 32"]
    C --> D[/"Print Fahrenheit (F)"/]
    D --> E(["End"])
```

---

## 2. Rectangle Area & Perimeter
**Python file:** [`../ex1_02_rectangle.py`](../ex1_02_rectangle.py)

### Algorithm
1. **Start**
2. Read `length` and `width`.
3. Compute `area = length * width`.
4. Compute `perimeter = 2 * (length + width)`.
5. Print `area` and `perimeter`.
6. **End**

### Flowchart (PNG & Mermaid)
![Rectangle Flowchart](02_rectangle_flowchart.png)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read length, width"/]
    B --> C["area = length × width\nperimeter = 2 × (length + width)"]
    C --> D[/"Print area, perimeter"/]
    D --> E(["End"])
```

---

## 3. Pass or Fail
**Python file:** [`../ex1_03_pass_or_fail.py`](../ex1_03_pass_or_fail.py)

### Algorithm
1. **Start**
2. Read student's `mark`.
3. If `mark >= 50`, print `"Pass"`.
4. Else, print `"Fail"`.
5. **End**

### Flowchart (PNG & Mermaid)
![Pass or Fail Flowchart](03_pass_or_fail_flowchart.png)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read mark"/]
    B --> C{"mark >= 50 ?"}
    C -- "Yes" --> D[/"Print 'Pass'"/]
    C -- "No" --> E[/"Print 'Fail'"/]
    D --> F(["End"])
    E --> F
```

---

## 4. Largest of Three Numbers
**Python file:** [`../ex1_04_largest_of_three.py`](../ex1_04_largest_of_three.py)

### Algorithm
1. **Start**
2. Read three numbers: `a`, `b`, `c`.
3. If `a >= b` and `a >= c`, set `largest = a`.
4. Else if `b >= a` and `b >= c`, set `largest = b`.
5. Else, set `largest = c`.
6. Print `largest`.
7. **End**

### Flowchart (PNG & Mermaid)
![Largest of Three Flowchart](04_largest_of_three_flowchart.png)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read a, b, c"/]
    B --> C{"a >= b and a >= c ?"}
    C -- "Yes" --> D["largest = a"]
    C -- "No" --> E{"b >= a and b >= c ?"}
    E -- "Yes" --> F["largest = b"]
    E -- "No" --> G["largest = c"]
    D --> H[/"Print largest"/]
    F --> H
    G --> H
    H --> I(["End"])
```
