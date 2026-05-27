class Solution {
    public boolean isPalindrome(String s) {

        s = s.replaceAll("[^a-zA-Z0-9]", "");
        s = s.toLowerCase();

        char[] charArray = s.toCharArray();

        char[] reversedString = new char[charArray.length];

        int j = 0;

        for (int i = charArray.length - 1; i >= 0; i--){
            reversedString[i] = charArray[j];
            j++;
        }

        if (Arrays.equals(charArray, reversedString)){
            return true;
        } else {
            return false;
        }
    }
}
