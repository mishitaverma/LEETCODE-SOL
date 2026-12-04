class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> notebook = new HashMap<>();

        for(int i = 0; i<nums.length; i++){
            int currentNum = nums[i];
            int partner = target - currentNum;
            if(notebook.containsKey(partner)){
                return new int[]{notebook.get(partner), i};
            }
            notebook.put(currentNum,i);
        }
        return new int[]{};
    }
}