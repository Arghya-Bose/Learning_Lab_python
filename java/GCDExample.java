public class GCDExample {
    public static void main(String[] args) {
        int a = 10, b = 5; // Example inputs

        while (b != 0) {
            int remainder = a % b;
            a = b;
            b = remainder;
        }

        System.out.println("GCD: " + a); // Output: GCD: 20
    }
}
