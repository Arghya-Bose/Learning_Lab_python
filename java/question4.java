class Main {
    public static void function123(int n) {
        System.out.println((1 - n) + " " + n);
    }

    public static void main(String[] args) {
        if (args.length < 1) {
            System.out.println("Please provide a number as a command-line argument.");
            return;
        }
        int n = Integer.parseInt(args[0]);  // Input from command-line arguments
        function123(n);
    }
}
