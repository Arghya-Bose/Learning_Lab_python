class question6 {
    public static void function123(int L, int R, int n) {
        // Calculate the sum from L to R using the sum formula
        int sum = 0;
        for (int i = L; i <= R; i++) {
            sum += i;
        }

        // Compare the sum with n and print the result
        if (sum == n) {
            System.out.println("neutral");
        } else if (sum > n) {
            System.out.println("decrease " + (sum - n));
        } else {
            System.out.println("add " + (n - sum));
        }
    }

    public static void main(String[] args) {
        int L = 5;
        int R = 7;
        int n = 18;
        function123(L, R, n);
    }
}
