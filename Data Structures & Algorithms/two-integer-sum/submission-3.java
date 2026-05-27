class Solution {
    public int[] twoSum(int[] nums, int target) {

        HashMap<Integer, Integer> numbersHashMap = new HashMap<Integer, Integer>();

        for (int i=0; i<nums.length; i++){
            numbersHashMap.put(nums[i], i);
        }

        for (int k = 0; k<nums.length; k++){
            if (numbersHashMap.get(target-nums[k]) != null && numbersHashMap.get(target-nums[k]) != k){
                if (k <= numbersHashMap.get(target-nums[k])){
                    return new int[] {k, (numbersHashMap.get(target-nums[k]))};
                } else{
                    return new int[] {numbersHashMap.get(target-nums[k]), k};
                }
            }
        }
        return null;
    }
}