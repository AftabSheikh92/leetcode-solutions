class Solution {
public:
    int myAtoi(string s) {
        int i = 0;
        int n = static_cast<int>(s.size());

        // 1. Skip leading spaces
        while (i < n && s[i] == ' ') {
            ++i;
        }

        // 2. Optional sign
        int sign = 1;
        if (i < n && (s[i] == '-' || s[i] == '+')) {
            sign = (s[i] == '-') ? -1 : 1;
            ++i;
        }

        // 3. Parse digits & clamp before 32-bit overflow
        int res = 0;
        while (i < n && isdigit(static_cast<unsigned char>(s[i]))) {
            int digit = s[i] - '0';
            if (res > INT_MAX / 10 || (res == INT_MAX / 10 && digit > INT_MAX % 10)) {
                return (sign == 1) ? INT_MAX : INT_MIN;
            }
            res = res * 10 + digit;
            ++i;
        }

        return res * sign;
    }
};
