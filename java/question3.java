class question3 {
    public static void function123(int n, int[] arr, int UNQ) {
        int count = 0;
        for (int i = 0; i < n; i++) {
            if (arr[i] < UNQ) {
                count++;
            }
        }
        if (count % 2 == UNQ % 2) {
            System.out.println("WOW");
        } else {
            System.out.println("OKAY");
        }
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 4, 100};
        int UNQ = 5;
        function123(arr.length, arr, UNQ);
    }
}
