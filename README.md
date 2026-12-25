# Introduction to AI & ML: Practicals

30 practicals: Units 1-2 in Prolog, Units 3-5 in Python.

## How to run
- Prolog (SWI-Prolog): `swipl -g main -t halt Unit-1/p01_knowledge_base.pl`
- Python: `python Unit-3/p13_blocks_world.py`
- Unit 5 libraries: `pip install -r requirements.txt`

## Index
| No. | Practical | Code |
|---|---|---|
| 1 | Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database) | [p01_knowledge_base.pl](Unit-1/p01_knowledge_base.pl) |
| 2 | Implement arithmetic operations, Factorial, and Fibonacci Series using recursion | [p02_arithmetic_recursion.pl](Unit-1/p02_arithmetic_recursion.pl) |
| 3 | Perform append, reverse, member search, and list length operations | [p03_list_operations.pl](Unit-1/p03_list_operations.pl) |
| 4 | Develop a timetable database and answer queries regarding faculty, subjects, and classrooms | [p04_timetable.pl](Unit-1/p04_timetable.pl) |
| 5 | Classify students as topper, average, and fail using rule-based reasoning | [p05_student_performance.pl](Unit-1/p05_student_performance.pl) |
| 6 | Implement Breadth-First Search (BFS) to find the shortest path in a graph | [p06_bfs.pl](Unit-1/p06_bfs.pl) |
| 7 | Implement Greedy Best-First Search using a heuristic function to find a path in a graph | [p07_greedy_best_first.pl](Unit-2/p07_greedy_best_first.pl) |
| 8 | Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate | [p08_a_star.pl](Unit-2/p08_a_star.pl) |
| 9 | Implement Hill Climbing for optimization problems | [p09_hill_climbing.pl](Unit-2/p09_hill_climbing.pl) |
| 10 | Solve an optimization problem using Simulated Annealing to escape local optima | [p10_simulated_annealing.pl](Unit-2/p10_simulated_annealing.pl) |
| 11 | Represent a Map-Coloring problem as a CSP and solve it using backtracking search | [p11_map_coloring.pl](Unit-2/p11_map_coloring.pl) |
| 12 | Solve the N-Queens problem using backtracking to satisfy CSP constraints | [p12_n_queens.pl](Unit-2/p12_n_queens.pl) |
| 13 | Represent the classic AI Blocks World Problem and check the validity of stacking states | [p13_blocks_world.py](Unit-3/p13_blocks_world.py) |
| 14 | Recommend elective courses based on student interests and skills | [p14_course_advisor.py](Unit-3/p14_course_advisor.py) |
| 15 | Apply the Resolution Principle and Unification to prove a theorem in First Order Logic | [p15_resolution.py](Unit-3/p15_resolution.py) |
| 16 | Represent knowledge using a Semantic Network and infer new facts using Forward Chaining | [p16_semantic_network.py](Unit-3/p16_semantic_network.py) |
| 17 | Create a Legal Eligibility Checker using rule-based reasoning | [p17_eligibility_checker.py](Unit-3/p17_eligibility_checker.py) |
| 18 | Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules | [p18_fault_diagnosis.py](Unit-3/p18_fault_diagnosis.py) |
| 19 | Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario | [p19_bayes_theorem.py](Unit-4/p19_bayes_theorem.py) |
| 20 | Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities | [p20_bayesian_network.py](Unit-4/p20_bayesian_network.py) |
| 21 | Handle uncertain reasoning using confidence values and probability weights | [p21_confidence_factors.py](Unit-4/p21_confidence_factors.py) |
| 22 | Predict weather conditions using probabilistic/Bayesian reasoning based on observations | [p22_weather_prediction.py](Unit-4/p22_weather_prediction.py) |
| 23 | Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics | [p23_tictactoe_minimax.py](Unit-4/p23_tictactoe_minimax.py) |
| 24 | Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree | [p24_alpha_beta.py](Unit-4/p24_alpha_beta.py) |
| 25 | Develop a simple Naive Bayes classifier for a small dataset | [p25_naive_bayes.py](Unit-5/p25_naive_bayes.py) |
| 26 | Apply Min-Max Scaling and Standardization techniques to numerical data | [p26_scaling.py](Unit-5/p26_scaling.py) |
| 27 | Predict examination outcomes using attendance and internal assessment data | [p27_exam_prediction.py](Unit-5/p27_exam_prediction.py) |
| 28 | Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints | [p28_bias_variance.py](Unit-5/p28_bias_variance.py) |
| 29 | Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN) | [p29_confusion_matrix.py](Unit-5/p29_confusion_matrix.py) |
| 30 | Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score | [p30_loan_approval.py](Unit-5/p30_loan_approval.py) |
