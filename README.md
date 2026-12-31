# LeetCode solutions

8 solved problems · Latest accepted solution per language

<!-- GITDIAGRAM:START -->
## 🏗️ Architecture

```mermaid
flowchart TD

subgraph group_submission_import["Submission import"]
  node_submitter(("Submitter"))
  node_import_py_importer["import.py importer<br/>[import.py]"]
end

subgraph group_solution_archive["Solution archive"]
  node_two_sum_solution["Two Sum solution<br/>[cpp.cpp]"]
  node_palindrome_number_solution["Palindrome Number solution<br/>[cpp.cpp]"]
  node_valid_parentheses_solution["Valid Parentheses solution<br/>[cpp.cpp]"]
  node_merge_two_sorted_lists_solution["Merge Two Sorted Lists solution<br/>[cpp.cpp]"]
  node_remove_duplicates_solution["Remove Duplicates solution<br/>[cpp.cpp]"]
  node_sqrtx_solution["SqrtX solution<br/>[cpp.cpp]"]
  node_binary_search_solution["Binary Search solution<br/>[cpp.cpp]"]
  node_reverse_integer_solution["Reverse Integer solution<br/>[cpp.cpp]"]
end

subgraph group_generated_catalog["Generated catalog"]
  node_readme_md_catalog["README.md catalog"]
  node_index_json[("index.json")]
end

node_submitter -->|"supplies accepted submissions"| node_import_py_importer
node_import_py_importer -->|"writes solution"| node_two_sum_solution
node_import_py_importer -->|"writes solution"| node_palindrome_number_solution
node_import_py_importer -->|"writes solution"| node_valid_parentheses_solution
node_import_py_importer -->|"writes solution"| node_merge_two_sorted_lists_solution
node_import_py_importer -->|"writes solution"| node_remove_duplicates_solution
node_import_py_importer -->|"writes solution"| node_sqrtx_solution
node_import_py_importer -->|"writes solution"| node_binary_search_solution
node_import_py_importer -->|"writes solution"| node_reverse_integer_solution
node_import_py_importer -->|"regenerates catalog"| node_readme_md_catalog
node_import_py_importer -->|"records metadata"| node_index_json

click node_import_py_importer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"
click node_two_sum_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0001-two-sum/cpp.cpp"
click node_palindrome_number_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0009-palindrome-number/cpp.cpp"
click node_valid_parentheses_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0020-valid-parentheses/cpp.cpp"
click node_merge_two_sorted_lists_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0021-merge-two-sorted-lists/cpp.cpp"
click node_remove_duplicates_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0026-remove-duplicates-from-sorted-array/cpp.cpp"
click node_sqrtx_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0069-sqrtx/cpp.cpp"
click node_binary_search_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0704-binary-search/cpp.cpp"
click node_reverse_integer_solution "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0007-reverse-integer/cpp.cpp"

classDef toneNeutral fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a
classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
classDef toneRose fill:#ffe4e6,stroke:#e11d48,stroke-width:1.5px,color:#881337
classDef toneIndigo fill:#e0e7ff,stroke:#4f46e5,stroke-width:1.5px,color:#312e81
classDef toneTeal fill:#ccfbf1,stroke:#0f766e,stroke-width:1.5px,color:#134e4a
class node_submitter,node_import_py_importer toneBlue
class node_two_sum_solution,node_palindrome_number_solution,node_valid_parentheses_solution,node_merge_two_sorted_lists_solution,node_remove_duplicates_solution,node_sqrtx_solution,node_binary_search_solution,node_reverse_integer_solution toneAmber
class node_readme_md_catalog,node_index_json toneMint
```

[Open in GitDiagram](https://gitdiagram.com/AftabSheikh92/leetcode-solutions)
<!-- GitDiagram source 7422e789acdf39bf7d0e97b1303adc60f6777ca5e4eb9bbba446b81ab96713a2 -->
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
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | [cpp](Medium/0007-reverse-integer/cpp.cpp) |

## Hard

| # | Problem | Code |
|---:|---|---|
