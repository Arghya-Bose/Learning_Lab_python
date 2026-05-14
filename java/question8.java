public class question8 {
    public static void main(String[] args) {
        String input = "abC";
        String result = "";
        System.out.println(input);

        for (int i = 0; i < input.length(); i++) {
            char ch = input.charAt(i);
            if (Character.isLowerCase(ch)) {
                result += Character.toUpperCase(ch);
            } else {
                result += Character.toLowerCase(ch);
            }
        }

        System.out.println(result); // Output: ABc
    }
}
