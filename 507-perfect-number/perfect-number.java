
class Solution {
    public boolean checkPerfectNumber(int num) {

        // Create a variable to store the sum of divisors
        int total = 0;

        // Check all numbers from 1 to num - 1
        for (int i = 1; i < num; i++) {

            // Check if i divides num completely
            if (num % i == 0) {

                // Add the divisor to total
                total += i;
            }
        }

        // Compare the sum of divisors with the original number
        if (total == num) {

            // Return true if both are equal
            return true;
        }
        else {

            // Return false if both are different
            return false;
        }
    }
}
