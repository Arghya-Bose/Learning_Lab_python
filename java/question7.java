import java.util.Arrays;

class question7 {
    public static void solve(int n, int[] array) {
        Arrays.sort(array);
        
        if (n % 2 == 0) {
            System.out.println((array[n / 2] + array[n / 2 - 1]) / 2.0);
        } else {
            System.out.println(array[n / 2]);
        }
    }

    public static void main(String[] args) {
        int array[]= {1,2,3};
        int n = array.length;
        solve(n, array);
    }
}
