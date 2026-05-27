class Solution {
    public boolean isValid(String s) {
        if (s.length() % 2 != 0){
            return false;
        } else if(s.length() == 0){
            return true;
        }

        char[] stringAsArray = s.toCharArray();

        Stack<Character> stack = new Stack<>();

        for (int j = 0; j < s.length(); j++){
            if (stringAsArray[j] == '{' || stringAsArray[j] == '[' || stringAsArray[j] == '('){
                stack.push(stringAsArray[j]);
                continue;
            }
            if (stack.empty() == false){
                switch(stringAsArray[j]){
                    case ')':
                        if (stack.peek() == '('){
                            stack.pop();
                        } else {
                            return false;
                        }
                        break;
                    case '}':
                        if (stack.peek() == '{'){
                            stack.pop();
                        } else {
                            return false;
                        }
                        break;
                    case ']':
                        if (stack.peek() == '['){
                            stack.pop();
                        } else {
                            return false;
                        }
                        break;
                    default:
                        break;
                }
            } else{
                return false;
            }
        }
        return stack.empty();
    }
}