class Solution {
    public int search(int[] nums, int target) {
       int start = 0;
       int end = (nums.length - 1);

       while (start <= end) {

        int midpoint = (start + (end-start)/2);

        if (nums[midpoint] == target) {
            return midpoint;
        } else if (nums[midpoint] > target) {
            end = midpoint - 1;
        } else if (nums[midpoint] < target)
            start = midpoint + 1;
       }

        return -1;
    }
}
