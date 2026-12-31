# LeetCode solutions

<!-- LEETCODE:COUNT:START -->
9 solved problems · Latest accepted solution per language
<!-- LEETCODE:COUNT:END -->

<!-- GITDIAGRAM:START -->
## 🏗️ Architecture

```mermaid
flowchart TD

subgraph group_submission_maintenance["Submission maintenance"]
  node_maintainer(("Maintainer"))
  node_submission_importer["Submission importer<br/>[import.py]"]
  node_accepted_submissions["Accepted submissions"]
  node_readme_and_index["README and index"]
end

subgraph group_problem_solutions["Problem solutions"]
  node_two_sum["Two Sum<br/>[cpp.cpp]"]
  node_palindrome_number["Palindrome Number<br/>[cpp.cpp]"]
  node_valid_parentheses["Valid Parentheses<br/>[cpp.cpp]"]
  node_merge_two_sorted_lists["Merge Two Sorted Lists<br/>[cpp.cpp]"]
  node_remove_duplicates["Remove Duplicates<br/>[cpp.cpp]"]
  node_sqrt_x["Sqrt X<br/>[cpp.cpp]"]
  node_binary_search["Binary Search<br/>[cpp.cpp]"]
  node_add_two_numbers["Add Two Numbers<br/>[cpp.cpp]"]
  node_reverse_integer["Reverse Integer<br/>[cpp.cpp]"]
end

node_maintainer -->|"submits accepted solutions"| node_submission_importer
node_accepted_submissions -->|"supplies submissions"| node_submission_importer
node_submission_importer -->|"updates listing"| node_readme_and_index
node_submission_importer -->|"writes solution"| node_two_sum
node_submission_importer -->|"writes solution"| node_palindrome_number
node_submission_importer -->|"writes solution"| node_valid_parentheses
node_submission_importer -->|"writes solution"| node_merge_two_sorted_lists
node_submission_importer -->|"writes solution"| node_remove_duplicates
node_submission_importer -->|"writes solution"| node_sqrt_x
node_submission_importer -->|"writes solution"| node_binary_search
node_submission_importer -->|"writes solution"| node_add_two_numbers
node_submission_importer -->|"writes solution"| node_reverse_integer

click node_submission_importer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"
click node_two_sum "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0001-two-sum/cpp.cpp"
click node_palindrome_number "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0009-palindrome-number/cpp.cpp"
click node_valid_parentheses "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0020-valid-parentheses/cpp.cpp"
click node_merge_two_sorted_lists "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0021-merge-two-sorted-lists/cpp.cpp"
click node_remove_duplicates "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0026-remove-duplicates-from-sorted-array/cpp.cpp"
click node_sqrt_x "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0069-sqrtx/cpp.cpp"
click node_binary_search "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0704-binary-search/cpp.cpp"
click node_add_two_numbers "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0002-add-two-numbers/cpp.cpp"
click node_reverse_integer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0007-reverse-integer/cpp.cpp"

classDef toneNeutral fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a
classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
classDef toneRose fill:#ffe4e6,stroke:#e11d48,stroke-width:1.5px,color:#881337
classDef toneIndigo fill:#e0e7ff,stroke:#4f46e5,stroke-width:1.5px,color:#312e81
classDef toneTeal fill:#ccfbf1,stroke:#0f766e,stroke-width:1.5px,color:#134e4a
class node_maintainer,node_submission_importer,node_accepted_submissions,node_readme_and_index toneBlue
class node_two_sum,node_palindrome_number,node_valid_parentheses,node_merge_two_sorted_lists,node_remove_duplicates,node_sqrt_x,node_binary_search,node_add_two_numbers,node_reverse_integer toneAmber
```

[Open in GitDiagram](https://gitdiagram.com/AftabSheikh92/leetcode-solutions)
<!-- GitDiagram source d5c39d741f39407705792b77bb55ffed4209b643747acd7bffd7d0d1eefce326 -->
<!-- GITDIAGRAM:END -->

<!-- LEETCODE:TABLES:START -->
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

## Hard

| # | Problem | Code |
|---:|---|---|
<!-- LEETCODE:TABLES:END -->
