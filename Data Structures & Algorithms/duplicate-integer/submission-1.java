class Solution {
    public boolean hasDuplicate(int[] nums) {
       HashMap<Integer, Integer> numbersInList = new HashMap<>();

       for (int i = 0; i < nums.length; i++){
            if (numbersInList.get(nums[i]) == null){
                numbersInList.put(nums[i], nums[i]);
            } else {
                return true;
            }
       }
       return false;
    }
}