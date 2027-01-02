# LeetCode solutions

11 solved problems · Latest accepted solution per language

<!-- GITDIAGRAM:START -->
## 🏗️ Architecture

```mermaid
flowchart TD

subgraph group_easy_solutions["Easy solutions"]
  node_two_sum["Two Sum<br/>[cpp.cpp]"]
  node_palindrome_number["Palindrome Number<br/>[cpp.cpp]"]
  node_valid_parentheses["Valid Parentheses<br/>[cpp.cpp]"]
  node_merge_two_sorted_lists["Merge Two Sorted Lists<br/>[cpp.cpp]"]
  node_remove_duplicates["Remove Duplicates<br/>[cpp.cpp]"]
  node_square_root["Square Root<br/>[cpp.cpp]"]
  node_binary_search["Binary Search<br/>[cpp.cpp]"]
end

subgraph group_hard_solutions["Hard solutions"]
  node_regex_matching["Regex Matching<br/>[cpp.cpp]"]
end

subgraph group_medium_solutions["Medium solutions"]
  node_add_two_numbers["Add Two Numbers<br/>[cpp.cpp]"]
  node_reverse_integer["Reverse Integer<br/>[cpp.cpp]"]
  node_string_to_integer_atoi["String To Integer Atoi<br/>[cpp.cpp]"]
end

subgraph group_submission_index["Submission index"]
  node_accepted_submission_importer["Accepted Submission Importer<br/>[import.py]"]
end

node_leetcode_judge{{"LeetCode judge"}}

node_leetcode_judge -->|"computes pair indices"| node_two_sum
node_leetcode_judge -->|"checks palindrome"| node_palindrome_number
node_leetcode_judge -->|"validates brackets"| node_valid_parentheses
node_leetcode_judge -->|"merges sorted lists"| node_merge_two_sorted_lists
node_leetcode_judge -->|"removes duplicates"| node_remove_duplicates
node_leetcode_judge -->|"computes square root"| node_square_root
node_leetcode_judge -->|"searches sorted array"| node_binary_search
node_leetcode_judge -->|"matches pattern"| node_regex_matching
node_leetcode_judge -->|"adds linked numbers"| node_add_two_numbers
node_leetcode_judge -->|"reverses integer"| node_reverse_integer
node_leetcode_judge -->|"parses integer"| node_string_to_integer_atoi
node_leetcode_judge -->|"imports accepted submissions"| node_accepted_submission_importer

click node_two_sum "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0001-two-sum/cpp.cpp"
click node_palindrome_number "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0009-palindrome-number/cpp.cpp"
click node_valid_parentheses "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0020-valid-parentheses/cpp.cpp"
click node_merge_two_sorted_lists "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0021-merge-two-sorted-lists/cpp.cpp"
click node_remove_duplicates "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0026-remove-duplicates-from-sorted-array/cpp.cpp"
click node_square_root "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0069-sqrtx/cpp.cpp"
click node_binary_search "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Easy/0704-binary-search/cpp.cpp"
click node_regex_matching "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Hard/0010-regular-expression-matching/cpp.cpp"
click node_add_two_numbers "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0002-add-two-numbers/cpp.cpp"
click node_reverse_integer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0007-reverse-integer/cpp.cpp"
click node_string_to_integer_atoi "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/Medium/0008-string-to-integer-atoi/cpp.cpp"
click node_accepted_submission_importer "https://github.com/AftabSheikh92/leetcode-solutions/blob/main/import.py"

classDef toneNeutral fill:#f8fafc,stroke:#334155,stroke-width:1.5px,color:#0f172a
classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
classDef toneRose fill:#ffe4e6,stroke:#e11d48,stroke-width:1.5px,color:#881337
classDef toneIndigo fill:#e0e7ff,stroke:#4f46e5,stroke-width:1.5px,color:#312e81
classDef toneTeal fill:#ccfbf1,stroke:#0f766e,stroke-width:1.5px,color:#134e4a
class node_two_sum,node_palindrome_number,node_valid_parentheses,node_merge_two_sorted_lists,node_remove_duplicates,node_square_root,node_binary_search toneBlue
class node_regex_matching toneAmber
class node_add_two_numbers,node_reverse_integer,node_string_to_integer_atoi toneMint
class node_accepted_submission_importer toneRose
class node_leetcode_judge toneIndigo
```

[Open in GitDiagram](https://gitdiagram.com/AftabSheikh92/leetcode-solutions)
<!-- GitDiagram source 22952a6c81e9c3ed1b94841800024d11f3c8920668a5a7654d551efc9b749fe8 -->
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
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | [cpp](Hard/0010-regular-expression-matching/cpp.cpp) |
