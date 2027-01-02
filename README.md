# LeetCode solutions

12 solved problems · Latest accepted solution per language

<!-- GITDIAGRAM:START -->
## 🏗️ Architecture

```mermaid
flowchart TD

subgraph group_importing["Importing"]
  node_submission_importer["Submission importer<br/>[import.py]"]
  node_submission_index["Submission index<br/>[import.py]"]
  node_readme_table_generator["README table generator<br/>[import.py]"]
end

subgraph group_solution_library["Solution library"]
  node_easy_solutions["Easy solutions<br/>[cpp.cpp]"]
  node_medium_solutions["Medium solutions<br/>[cpp.cpp]"]
  node_hard_solutions["Hard solutions<br/>[cpp.cpp]"]
end

node_submission_importer -->|"writes accepted code"| node_easy_solutions
node_submission_importer -->|"tracks latest solution"| node_submission_index
node_submission_importer -->|"regenerates README table"| node_readme_table_generator

click node_submission_importer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"
click node_submission_index "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"
click node_readme_table_generator "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"
click node_easy_solutions "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0001-two-sum/cpp.cpp"
click node_medium_solutions "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Hard/0010-regular-expression-matching/cpp.cpp"
click node_hard_solutions "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Hard/0004-median-of-two-sorted-arrays/cpp.cpp"

classDef toneNeutral fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a
classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
classDef toneRose fill:#ffe4e6,stroke:#e11d48,stroke-width:1.5px,color:#881337
classDef toneIndigo fill:#e0e7ff,stroke:#4f46e5,stroke-width:1.5px,color:#312e81
classDef toneTeal fill:#ccfbf1,stroke:#0f766e,stroke-width:1.5px,color:#134e4a
class node_submission_importer,node_submission_index,node_readme_table_generator toneBlue
class node_easy_solutions,node_medium_solutions,node_hard_solutions toneAmber
```

[Open in GitDiagram](https://gitdiagram.com/AftabSheikh92/leetcode-solutions)
<!-- GitDiagram source 4e8a58277ab376438ab1ad451c50a87f68cf9c1ad6a6ba428580fcf393bb9a4e -->
<!-- GITDIAGRAM:END -->

## Easy

| # | Problem | Code |
|---:|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | [cpp](Easy/0001-two-sum/cpp.cpp) |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | [cpp](Easy/0009-palindrome-number/cpp.cpp) |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | [cpp](Easy/0020-valid-parentheses/cpp.cpp) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | [cpp](Easy/0021-merge-two-sorted-lists/cpp.cpp) |
| 26 | [Remove Duplicates From Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | [cpp](Easy/0026-remove-duplicates-from-sorted-array/cpp.cpp) |
| 69 | [Sqrtx](https://leetcode.com/problems/sqrtx/) | [cpp](Easy/0069-sqrtx/cpp.cpp) |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | [cpp](Easy/0704-binary-search/cpp.cpp) |

## Medium

| # | Problem | Code |
|---:|---|---|
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | [cpp](Medium/0002-add-two-numbers/cpp.cpp) |
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | [cpp](Medium/0007-reverse-integer/cpp.cpp) |
| 8 | [String To Integer Atoi](https://leetcode.com/problems/string-to-integer-atoi/) | [cpp](Medium/0008-string-to-integer-atoi/cpp.cpp) |

## Hard

| # | Problem | Code |
|---:|---|---|
| 4 | [Median Of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | [cpp](Hard/0004-median-of-two-sorted-arrays/cpp.cpp) |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | [cpp](Hard/0010-regular-expression-matching/cpp.cpp) |
