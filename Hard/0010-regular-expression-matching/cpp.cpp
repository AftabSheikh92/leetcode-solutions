#include <string>
#include <vector>

using namespace std;

class Solution {
public:
    bool isMatch(string s, string p) {
        int m = static_cast<int>(s.size());
        int n = static_cast<int>(p.size());
        // -1 = uncomputed, 0 = false, 1 = true
        vector<vector<int>> memo(m + 1, vector<int>(n + 1, -1));
        return dfs(0, 0, s, p, memo);
    }

private:
    bool dfs(int i, int j, const string& s, const string& p, vector<vector<int>>& memo) {
        int m = static_cast<int>(s.size());
        int n = static_cast<int>(p.size());

        if (j == n) {
            return i == m;
        }
        if (memo[i][j] != -1) {
            return memo[i][j] == 1;
        }

        bool firstMatch = (i < m) && (s[i] == p[j] || p[j] == '.');
        bool ans = false;

        if (j + 1 < n && p[j + 1] == '*') {
            // 0 occurrences of p[j]*, OR 1+ occurrences if firstMatch
            ans = dfs(i, j + 2, s, p, memo) || (firstMatch && dfs(i + 1, j, s, p, memo));
        } else {
            ans = firstMatch && dfs(i + 1, j + 1, s, p, memo);
        }

        memo[i][j] = ans ? 1 : 0;
        return ans;
    }
};
